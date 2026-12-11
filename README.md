# CAPIO Packaging Repository (Spack & EasyBuild / EESSI)

This repository stores the [Spack](https://spack.readthedocs.io/) package repository and [EasyBuild](https://docs.easybuild.io/) / [EESSI](https://www.eessi.io/) recipes for **CAPIO** (`High-Performance-IO/capio`), **CAPIO-CL** (`High-Performance-IO/CAPIO-CL`), and **CALF** (`High-Performance-IO/calf`), maintained by the High-Performance IO organization.

---

## Spack Installation

> [!NOTE]
> Requires **Spack >= v1.0.0** (compatible with Spack v1.0, v1.1, and **v1.2.x** via Package API `v2.2`).

1. **Add this repository to Spack**

   From GitHub:
   ```bash
   spack repo add https://github.com/High-Performance-IO/hpio-recipes.git
   ```

   Or from a local clone (pass the package repository directory directly):
   ```bash
   spack repo add ./spack/repos/spack_repo/hpio
   ```

2. **Verify the repository was added successfully**
   ```bash
   spack repo list
   ```
   Expected output includes an entry for `hpio`:
   ```text
   [+] hpio       v2.2    ~/.spack/package_repos/.../spack/repos/spack_repo/hpio
   [+] builtin    v2.2    ~/.spack/package_repos/.../repos/spack_repo/builtin
   ```

3. **Install and load CAPIO, CAPIO-CL, or CALF**
   ```bash
   # Install the latest CAPIO release (2.0.0, default)
   spack install capio@2.0.0

   # Or install without MPI (MTCL / single-node mode)
   spack install capio@2.0.0 ~mpi

   # Or enable debug logging (automatically selects build_type=Debug)
   spack install capio@2.0.0 +log

   # Or install the development branch / legacy 1.0.0 release
   spack install capio@master
   spack install capio@1.0.0

   # Install CAPIO-CL or CALF
   spack install capio-cl@2.1.1
   spack install calf@0.3.2
   ```

   Load and verify:
   ```bash
   spack load capio
   capio_server --help
   ```

### Available Spack Variants

#### `capio` (`2.0.0+`)

| Variant         | Default   | Description                                                           |
|-----------------|-----------|-----------------------------------------------------------------------|
| `build_type`    | `Release` | CMake build type (`Debug`, `Release`, `RelWithDebInfo`, `MinSizeRel`) |
| `mpi`           | `True`    | Enable MPI server backends (`mpi` and `mpisync`)                      |
| `server`        | `True`    | Build `capio_server`                                                  |
| `posix`         | `True`    | Build `libcapio_posix.so` and `libcapio_posix_fs.so`                  |
| `memory_checks` | `full`    | Server node memory checks (`full`, `fast`, `none`)                    |
| `log`           | `False`   | Enable CAPIO logger (requires `build_type=Debug`)                     |
| `tests`         | `False`   | Build CAPIO test suite                                                |

#### `capio-cl` (`2.0.3+`)

| Variant      | Default   | Description                                                           |
|--------------|-----------|-----------------------------------------------------------------------|
| `build_type` | `Release` | CMake build type (`Debug`, `Release`, `RelWithDebInfo`, `MinSizeRel`) |
| `tests`      | `False`   | Build CAPIO-CL test suite                                             |
| `python`     | `False`   | Build Python bindings for CAPIO-CL                                    |
| `protobuf`   | `False`   | Enable Google Protobuf logging component in CALF                      |

#### `calf` (`0.3.0+`)

| Variant      | Default   | Description                                                           |
|--------------|-----------|-----------------------------------------------------------------------|
| `build_type` | `Release` | CMake build type (`Debug`, `Release`, `RelWithDebInfo`, `MinSizeRel`) |
| `log`        | `True`    | Enable CALF logging globally by default                               |
| `protobuf`   | `False`   | Enable Google Protobuf C++ logging component                          |
| `tests`      | `False`   | Enable CALF unit tests                                                |
| `python`     | `False`   | Build Python bindings for CALF                                        |

---

## EasyBuild & EESSI

EasyBuild easyconfigs live under [easybuild/easyconfigs/c/](easybuild/easyconfigs/c/), structured to match `easybuilders/easybuild-easyconfigs` and ready for integration into `EESSI/software-layer`:

- [CAPIO-2.0.0-gompi-2026.1.eb](easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-gompi-2026.1.eb) — Targets `gompi/2026.1` (`CMake/3.31.11`, depends on `CALF/0.3.2`, `CAPIO-CL/2.2.0` and `yaml-cpp/0.9.0`, compatible with **EESSI 2026.06**).
- [CAPIO-CL-2.2.0-GCCcore-15.2.0.eb](easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.2.0-GCCcore-15.2.0.eb) — Targets `GCCcore/15.2.0` (`CMake/3.31.11`, depends on `CALF/0.3.2` and `yaml-cpp/0.9.0`, compatible with **EESSI 2026.06**).
- [CALF-0.3.2-GCCcore-15.2.0.eb](easybuild/easyconfigs/c/CALF/CALF-0.3.2-GCCcore-15.2.0.eb) — Targets `GCCcore/15.2.0` (`CMake/3.31.11`, compatible with **EESSI 2026.06**).

The easyconfigs pre-declare all nested `FetchContent` and `ExternalProject` dependencies in `sources` with verified SHA-256 `checksums` and configure CMake for offline EasyBuild and EESSI builds.

### Local Testing with EasyBuild

From the repository root, validate and build with EasyBuild:

```bash
eb --check-style \
  easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-gompi-2026.1.eb \
  easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.2.0-GCCcore-15.2.0.eb \
  easybuild/easyconfigs/c/CALF/CALF-0.3.2-GCCcore-15.2.0.eb

eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-gompi-2026.1.eb
eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.2.0-GCCcore-15.2.0.eb
eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CALF/CALF-0.3.2-GCCcore-15.2.0.eb
```

### Submitting to upstream EasyBuild

[scripts/eb-pr.sh](scripts/eb-pr.sh) opens and tests pull requests against `easybuilders/easybuild-easyconfigs` from an Ubuntu 24.04 container. It needs Docker, a fork of that repository, an SSH key loaded in `ssh-agent`, and a classic GitHub token with the `public_repo` and `gist` scopes. The token is prompted for and never saved.

```bash
scripts/eb-pr.sh check                      # style and checksum check
scripts/eb-pr.sh new-pr                     # dry run, then open a PR after confirmation
scripts/eb-pr.sh test <PR>                  # build the PR without uploading anything
scripts/eb-pr.sh test <PR> --upload         # build and upload the test report
scripts/eb-pr.sh update-pr <PR> "message" path/to/changed.eb
```

The fork is expected under `High-Performance-IO`; override with `EASYBUILD_GITHUB_ORG` (empty for a personal fork) and `EASYBUILD_GITHUB_USER`.

### Local Testing in EESSI

From the repository root, initialize EESSI (`2026.06`), load `EESSI-extend`, and build with EasyBuild:

```bash
source /cvmfs/software.eessi.io/versions/2026.06/init/bash
export EESSI_USER_INSTALL="$HOME/eessi-user"
mkdir -p "$EESSI_USER_INSTALL"
module load EESSI-extend

eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-gompi-2026.1.eb
eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.2.0-GCCcore-15.2.0.eb
eb --robot --robot-paths="$PWD/easybuild/easyconfigs:" easybuild/easyconfigs/c/CALF/CALF-0.3.2-GCCcore-15.2.0.eb
```

### Verifying the Modules

After building with either EasyBuild or EESSI, load and verify the modules:

```bash
module load CAPIO/2.0.0-gompi-2026.1
capio_server --help
ls -l "$EBROOTCAPIO/lib/libcapio_posix.so" "$EBROOTCAPIO/lib/libcapio_posix_fs.so"

module load CAPIO-CL/2.2.0-GCCcore-15.2.0
ls -l "$EBROOTCAPIOMINCL/lib/liblibcapio_cl.a" "$EBROOTCAPIOMINCL/include/capiocl.hpp"

module load CALF/0.3.2-GCCcore-15.2.0
ls -l "$EBROOTCALF/include/calf/StlLogger.h" "$EBROOTCALF/lib/cmake/CALF/CALFConfig.cmake"
```
