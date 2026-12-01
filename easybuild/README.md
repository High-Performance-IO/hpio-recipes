# EasyBuild & EESSI Recipes for CAPIO

This directory contains the [EasyBuild](https://docs.easybuild.io/) easyconfigs for **CAPIO**, structured to match `easybuilders/easybuild-easyconfigs` and ready for integration into the [EESSI](https://www.eessi.io/) software layer (`EESSI/software-layer`).

## Available EasyConfigs

- [CAPIO-2.0.0-alpha.1-gompi-2026.1.eb](easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb) — Targets **EESSI 2026.06** (`gompi/2026.1`, `CMake/3.31.11`).

The easyconfig pre-declares all nested `FetchContent` and `ExternalProject` dependencies (`CAPIO-CL`, `CALF`, `MTCL`, `yaml-cpp`, `tomlplusplus`, `jsoncons`, `syscall_intercept`, and `capstone`) in `sources` with verified SHA-256 `checksums` and configures CMake with `-DFETCHCONTENT_FULLY_DISCONNECTED=ON` so builds succeed in offline EasyBuild and EESSI build environments.

## Local Testing with EasyBuild

From the repository root, validate and build with EasyBuild:

```bash
eb --check-style easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
```

Then load and verify the module:

```bash
module load CAPIO/2.0.0-alpha.1-gompi-2026.1
capio_server --help
ls -l "$EBROOTCAPIO/lib/libcapio_posix.so" "$EBROOTCAPIO/lib/libcapio_posix_fs.so"
```

## Local Testing in EESSI

From the repository root, initialize EESSI (`2026.06`), load `EESSI-extend`, and build with EasyBuild:

```bash
source /cvmfs/software.eessi.io/versions/2026.06/init/bash
export EESSI_USER_INSTALL="$HOME/eessi-user"
mkdir -p "$EESSI_USER_INSTALL"
module load EESSI-extend

eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
```

Then load and verify the module:

```bash
module load CAPIO/2.0.0-alpha.1-gompi-2026.1
capio_server --help
ls -l "$EBROOTCAPIO/lib/libcapio_posix.so" "$EBROOTCAPIO/lib/libcapio_posix_fs.so"
```

## Contributing to EasyBuild & EESSI

1. **Contribute the easyconfig to `easybuilders/easybuild-easyconfigs`**:
   Copy the `.eb` file into `easybuild/easyconfigs/c/CAPIO/` in a fork of `easybuilders/easybuild-easyconfigs`, run `eb --check-style`, and open a Pull Request.

2. **Add CAPIO to `EESSI/software-layer`**:
   - For **EESSI 2026.06** (note: `riscv64` support in CAPIO is still in progress, so use the `no_riscv` easystack), add the entry to `easystacks/software.eessi.io/2026.06/no_riscv/eessi-2026.06-eb-5.4.2-2026.1.yml`:
     ```yaml
     - CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
     ```
   - If opening the `EESSI/software-layer` PR before the easyconfig is included in a released EasyBuild version, attach `from-commit`:
     ```yaml
     - CAPIO-2.0.0-alpha.1-gompi-2026.1.eb:
         options:
           from-commit: <easybuild-easyconfigs-commit>
     ```
