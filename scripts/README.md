# Submitting easyconfigs to EasyBuild

`eb-pr.sh` opens and tests pull requests against
[easybuilders/easybuild-easyconfigs](https://github.com/easybuilders/easybuild-easyconfigs).
EasyBuild runs inside an Ubuntu 24.04 container, so you don't need it on your machine, and the
build does not depend on your host's compiler or glibc.

## One-time setup

1. **Docker**, usable without `sudo`.
2. **A fork** of `easybuild-easyconfigs`. The script expects it under `High-Performance-IO`
   (see [Configuration](#configuration) to use a personal fork).
3. **An SSH key** registered on GitHub, with write access to the fork. Check it and load it:
   ```bash
   ssh -T git@github.com
   ssh-add -l || ssh-add
   ```
4. **A classic GitHub token** from <https://github.com/settings/tokens/new> with only the
   `public_repo` and `gist` scopes. The token from `gh auth token` is not accepted by EasyBuild.

The script asks for the token each time it needs it. Input is hidden and the token is never
saved on your machine.

## Releasing a new version

Run these from the repository root.

### 1. Update the easyconfigs

Add or edit the files under `easybuild/easyconfigs/`. For a new version, update `version`, the
file name, dependency versions and `checksums`. To compute a checksum:

```bash
curl -sSL <source-url> | sha256sum
```

### 2. Check them

```bash
scripts/eb-pr.sh check path/to/file.eb
```

### 3. Open the pull request

```bash
scripts/eb-pr.sh new-pr path/to/file.eb [more.eb ...]
```

This runs the checks and a dry run, then asks for confirmation before creating anything on
GitHub. Include every easyconfig that is not yet upstream, including new dependencies. Note the
PR number it prints.

Without file arguments, `check` and `new-pr` use **every** easyconfig in the repository.

### 4. Test it

```bash
scripts/eb-pr.sh test <PR>            # build only, nothing is uploaded
scripts/eb-pr.sh test <PR> --upload   # build, then post the test report on the PR
```

The first build compiles the whole toolchain and can take hours. Later runs reuse it. If the
build fails, nothing is uploaded.

Test suites are skipped (`--skip-test-step`) while building, to save time and because some hang
inside Docker. With `--upload`, the easyconfigs in your PR are then rebuilt with tests enabled.

### 5. Apply review changes

Edit the files, then push only the ones you changed:

```bash
scripts/eb-pr.sh update-pr <PR> "address review comments" path/to/changed.eb
```

Then run `test <PR> --upload` again.

## Configuration

| Variable                | Default               | Description                                |
|-------------------------|-----------------------|--------------------------------------------|
| `EASYBUILD_GITHUB_USER` | `marcoSanti`          | GitHub account that owns the token         |
| `EASYBUILD_GITHUB_ORG`  | `High-Performance-IO` | Owner of the fork; empty for a personal one |
| `EB_CONTAINER_HOME`     | `~/eb-container/home` | Where builds and downloaded sources persist |
| `EB_IMAGE`              | `hpio-easybuild`      | Name of the Docker image                   |

For example, to use a personal fork:

```bash
EASYBUILD_GITHUB_ORG= scripts/eb-pr.sh new-pr path/to/file.eb
```

GitHub does not let upstream maintainers push fixes to a PR coming from an organization's fork,
so you have to apply any such changes yourself with `update-pr`.

## Troubleshooting

| Problem                          | Fix                                                                  |
|----------------------------------|----------------------------------------------------------------------|
| `no SSH agent`                   | `eval $(ssh-agent) && ssh-add`                                       |
| `run 'ssh -T git@github.com'`    | Run that command once and accept GitHub's host key                   |
| Token rejected                   | Create a new classic token (`ghp_...`) with `public_repo` and `gist` |
| A build fails                    | `scripts/eb-pr.sh shell`, then `eb --from-pr <PR> --robot --skip-test-step` |

Logs of a failed build disappear when its container exits, so reproduce the failure from
`shell` to read them.

## Broken upstream dependencies

If a dependency fails because of a problem already fixed on EasyBuild's `develop` branch (for
example a source file that no longer downloads), save the fixed easyconfig under
`~/eb-container/home/overrides/`. `test` uses it instead of the one shipped with EasyBuild.
Remove it after updating EasyBuild.

## Updating EasyBuild

The EasyBuild version is pinned in [easybuild-container/Dockerfile](easybuild-container/Dockerfile).
Change it there; the image is rebuilt on the next run.

## Cleaning up

This deletes the image and all cached builds:

```bash
rm -rf ~/eb-container
docker rmi hpio-easybuild
```
