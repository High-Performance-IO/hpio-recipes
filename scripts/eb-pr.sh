#!/usr/bin/env bash
# Submit and test EasyBuild pull requests from an Ubuntu 24.04 container.
# The GitHub token is prompted for when needed and is never saved on the host.
set -euo pipefail

REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
IMAGE=${EB_IMAGE:-hpio-easybuild}
STATE=${EB_CONTAINER_HOME:-$HOME/eb-container/home}   # builds and sources persist here
GITHUB_USER=${EASYBUILD_GITHUB_USER:-marcoSanti}
GITHUB_ORG=${EASYBUILD_GITHUB_ORG-High-Performance-IO} # set to empty for a personal fork
TOKEN=""

usage() {
    cat <<USAGE
Usage: scripts/eb-pr.sh <command>

  check  [file.eb ...]               Style and checksum check
  new-pr [file.eb ...]               Check, show a dry run, then open a PR after confirmation
  update-pr <PR> "<message>" file.eb ...
                                     Push changed easyconfigs to an existing PR
  test <PR>                          Build the PR (nothing is uploaded)
  test <PR> --upload                 Build the PR, then upload the test report
  shell                              Open a shell in the container

Without files, check and new-pr use every easyconfig under easybuild/easyconfigs.
Environment: EASYBUILD_GITHUB_USER ($GITHUB_USER), EASYBUILD_GITHUB_ORG ($GITHUB_ORG),
             EB_CONTAINER_HOME ($STATE)
USAGE
}

die() { echo "error: $*" >&2; exit 1; }

ask_token() {
    [ -n "$TOKEN" ] && return
    [ -t 0 ] || die "a terminal is needed to ask for the GitHub token"
    read -rsp "GitHub token for $GITHUB_USER (classic, scopes public_repo + gist): " TOKEN
    echo
    [ -n "$TOKEN" ] || die "no token given"
}

# run [--ssh] command...  : run a command in the container, with the token if one was asked for
run() {
    local args=(--rm -i --user "$(id -u):$(id -g)"
        -v "$STATE:/home/eb" -v "$REPO:/repo:ro" -w /repo
        -e "EASYBUILD_GITHUB_USER=$GITHUB_USER")
    [ -t 0 ] && args+=(-t)
    [ -n "$GITHUB_ORG" ] && args+=(-e "EASYBUILD_GITHUB_ORG=$GITHUB_ORG")
    if [ "$1" = "--ssh" ]; then
        shift
        [ -S "${SSH_AUTH_SOCK:-}" ] || die "no SSH agent; run: eval \$(ssh-agent) && ssh-add"
        [ -f "$HOME/.ssh/known_hosts" ] || die "run 'ssh -T git@github.com' once first"
        args+=(-v "$SSH_AUTH_SOCK:/ssh-agent" -e SSH_AUTH_SOCK=/ssh-agent
            -v /etc/passwd:/etc/passwd:ro
            -v "$HOME/.ssh/known_hosts:/tmp/known_hosts:ro"
            -e "GIT_SSH_COMMAND=ssh -o UserKnownHostsFile=/tmp/known_hosts"
            -e "GIT_AUTHOR_NAME=$(git -C "$REPO" config user.name)"
            -e "GIT_AUTHOR_EMAIL=$(git -C "$REPO" config user.email)"
            -e "GIT_COMMITTER_NAME=$(git -C "$REPO" config user.name)"
            -e "GIT_COMMITTER_EMAIL=$(git -C "$REPO" config user.email)")
    fi
    if [ -z "$TOKEN" ]; then
        docker run "${args[@]}" "$IMAGE" "$@"
        return
    fi
    # The keyring lives in the container's /tmp and disappears with it. EB_TOKEN is unset
    # before eb starts, so that it cannot end up in an uploaded test report.
    EB_TOKEN="$TOKEN" docker run "${args[@]}" -e EB_TOKEN -e XDG_DATA_HOME=/tmp/keyring "$IMAGE" \
        bash -c 'python -c "
import os, keyring
from easybuild.tools.github import KEYRING_GITHUB_TOKEN
keyring.set_password(KEYRING_GITHUB_TOKEN, os.environ[\"EASYBUILD_GITHUB_USER\"], os.environ[\"EB_TOKEN\"])
" && unset EB_TOKEN && exec "$@"' bash "$@"
}

# Easyconfig paths relative to the repository root, from the arguments or all of them
collect_files() {
    FILES=()
    if [ $# -eq 0 ]; then
        mapfile -t FILES < <(cd "$REPO" && find easybuild/easyconfigs -name '*.eb' | sort)
    else
        local f path
        for f in "$@"; do
            [ -f "$f" ] || die "no such file: $f"
            path=$(realpath "$f")
            [[ $path == "$REPO"/* ]] || die "$f is outside the repository"
            FILES+=("${path#"$REPO"/}")
        done
    fi
    [ ${#FILES[@]} -gt 0 ] || die "no easyconfigs found"
    printf 'Easyconfigs:\n'; printf '  %s\n' "${FILES[@]}"
}

cmd=${1:-help}
[ $# -gt 0 ] && shift
case $cmd in
    help|-h|--help) usage; exit 0 ;;
    check|new-pr|update-pr|test|shell) ;;
    *) usage >&2; exit 1 ;;
esac

command -v docker >/dev/null || die "docker is not installed"
mkdir -p "$STATE"
# Cached after the first time, rebuilt only when the Dockerfile changes
docker build -q -t "$IMAGE" "$REPO/scripts/easybuild-container" >/dev/null

case $cmd in
    check)
        collect_files "$@"
        run eb --check-contrib "${FILES[@]}"
        ;;
    new-pr)
        collect_files "$@"
        run eb --check-contrib "${FILES[@]}"
        ask_token
        run --ssh eb --new-pr "${FILES[@]}" --dry-run
        read -rp "Open this pull request on GitHub? [y/N] " answer
        [[ $answer == [yY] ]] || die "aborted, nothing was submitted"
        run --ssh eb --new-pr "${FILES[@]}"
        ;;
    update-pr)
        [ $# -ge 3 ] || die 'usage: update-pr <PR> "<message>" file.eb ...'
        pr=$1 message=$2; shift 2
        collect_files "$@"
        run eb --check-contrib "${FILES[@]}"
        ask_token
        run --ssh eb --update-pr "$pr" "${FILES[@]}" --pr-commit-msg "$message"
        ;;
    test)
        [[ ${1:-} =~ ^[0-9]+$ ]] || die "usage: test <PR> [--upload]"
        pr=$1
        [[ -z ${2:-} || ${2:-} == --upload ]] || die "unknown option: $2"
        # Ask now, so that the upload does not wait for input after a long build
        [ "${2:-}" = --upload ] && ask_token
        # Build without the token first: a failed build is never posted to the PR.
        # Test suites are skipped to save time, and because some hang inside Docker.
        TOKEN_SAVED=$TOKEN TOKEN=""
        # Easyconfigs in $STATE/overrides take precedence over the ones shipped with
        # EasyBuild, to work around broken upstream dependencies
        robot=--robot
        [ -d "$STATE/overrides" ] && robot=--robot=/home/eb/overrides:
        run eb --from-pr "$pr" "$robot" --skip-test-step
        TOKEN=$TOKEN_SAVED
        if [ "${2:-}" = --upload ]; then
            run eb --from-pr "$pr" "$robot" --force --upload-test-report
        fi
        ;;
    shell)
        run bash
        ;;
esac
