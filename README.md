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
   # Install the latest CAPIO v2 pre-release (2.0.0-alpha.1, default)
   spack install capio@2.0.0-alpha.1

   # Or install without MPI (MTCL / single-node mode)
   spack install capio@2.0.0-alpha.1 ~mpi

   # Or enable debug logging (automatically selects build_type=Debug)
   spack install capio@2.0.0-alpha.1 +log

   # Or install the development branch / legacy 1.0.0 release
   spack install capio@master
   spack install capio@1.0.0

   # Install CAPIO-CL or CALF
   spack install capio-cl@2.1.0
   spack install calf@0.3.1
   ```

   Load and verify:
   ```bash
   spack load capio
   capio_server --help
   ```

### Available Spack Variants

#### `capio` (`2.0.0-alpha.1+`)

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

- [CAPIO-2.0.0-alpha.1-gompi-2026.1.eb](easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb) — Targets `gompi/2026.1` (`CMake/3.31.11`, compatible with **EESSI 2026.06**).
- [CAPIO-CL-2.1.0-GCCcore-15.2.0.eb](easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.1.0-GCCcore-15.2.0.eb) — Targets `GCCcore/15.2.0` (`CMake/3.31.11`, compatible with **EESSI 2026.06**).
- [CALF-0.3.1-GCCcore-15.2.0.eb](easybuild/easyconfigs/c/CALF/CALF-0.3.1-GCCcore-15.2.0.eb) — Targets `GCCcore/15.2.0` (`CMake/3.31.11`, compatible with **EESSI 2026.06**).

The easyconfigs pre-declare all nested `FetchContent` and `ExternalProject` dependencies in `sources` with verified SHA-256 `checksums` and configure CMake for offline EasyBuild and EESSI builds.

### Local Testing with EasyBuild

From the repository root, validate and build with EasyBuild:

```bash
eb --check-style \
  easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb \
  easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.1.0-GCCcore-15.2.0.eb \
  easybuild/easyconfigs/c/CALF/CALF-0.3.1-GCCcore-15.2.0.eb

eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
eb --robot easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.1.0-GCCcore-15.2.0.eb
eb --robot easybuild/easyconfigs/c/CALF/CALF-0.3.1-GCCcore-15.2.0.eb
```

### Local Testing in EESSI

From the repository root, initialize EESSI (`2026.06`), load `EESSI-extend`, and build with EasyBuild:

```bash
source /cvmfs/software.eessi.io/versions/2026.06/init/bash
export EESSI_USER_INSTALL="$HOME/eessi-user"
mkdir -p "$EESSI_USER_INSTALL"
module load EESSI-extend

eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
eb --robot easybuild/easyconfigs/c/CAPIO-CL/CAPIO-CL-2.1.0-GCCcore-15.2.0.eb
eb --robot easybuild/easyconfigs/c/CALF/CALF-0.3.1-GCCcore-15.2.0.eb
```

### Verifying the Modules

After building with either EasyBuild or EESSI, load and verify the modules:

```bash
module load CAPIO/2.0.0-alpha.1-gompi-2026.1
capio_server --help
ls -l "$EBROOTCAPIO/lib/libcapio_posix.so" "$EBROOTCAPIO/lib/libcapio_posix_fs.so"

module load CAPIO-CL/2.1.0-GCCcore-15.2.0
ls -l "$EBROOTCAPIOMINCL/lib/liblibcapio_cl.a"

module load CALF/0.3.1-GCCcore-15.2.0
ls -l "$EBROOTCALF/include/calf/StlLogger.h"
```

### Contributing to EasyBuild & EESSI

1. **Contribute the easyconfigs to `easybuilders/easybuild-easyconfigs`**:
   Copy the `.eb` files into `easybuild/easyconfigs/c/<package>/` in a fork of `easybuilders/easybuild-easyconfigs`, run `eb --check-style`, and open a Pull Request.

2. **Add CAPIO, CAPIO-CL, and CALF to `EESSI/software-layer`**:
   - For **EESSI 2026.06** (note: `riscv64` support in CAPIO is still in progress, so use the `no_riscv` easystack for `CAPIO`), add the entries to `easystacks/software.eessi.io/2026.06/no_riscv/eessi-2026.06-eb-5.4.2-2026.1.yml` (and `easystacks/software.eessi.io/2026.06/eessi-2026.06-eb-5.4.2-2026.1.yml` for `CAPIO-CL` and `CALF`):
     ```yaml
     - CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
     - CAPIO-CL-2.1.0-GCCcore-15.2.0.eb
     - CALF-0.3.1-GCCcore-15.2.0.eb
     ```
   - If opening the `EESSI/software-layer` PR before the easyconfig is included in a released EasyBuild version, attach `from-commit`:
     ```yaml
     - CAPIO-2.0.0-alpha.1-gompi-2026.1.eb:
         options:
           from-commit: <easybuild-easyconfigs-commit>
     ```
