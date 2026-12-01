# CAPIO Packaging Repository (Spack & EasyBuild / EESSI)

This repository stores the [Spack](https://spack.readthedocs.io/) package repository and [EasyBuild](https://docs.easybuild.io/) / [EESSI](https://www.eessi.io/) recipes for **CAPIO** (`High-Performance-IO/capio`), maintained by the High-Performance IO organization.

## Repository Layout

```text
.
├── .github/
│   └── workflows/
│       └── ci.yml                            # CI pipeline testing Spack, EasyBuild & EESSI builds
├── spack-repo-index.yaml                     # Spack repository index (Package API v2.2)
├── spack/
│   └── repos/
│       └── spack_repo/
│           └── hpio/
│               ├── repo.yaml
│               └── packages/
│                   └── capio/
│                       └── package.py
└── easybuild/
    ├── README.md                             # EasyBuild & EESSI integration and testing guide
    └── easyconfigs/
        └── c/
            └── CAPIO/
                └── CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
```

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

3. **Install and load CAPIO**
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
   ```

   Load and verify:
   ```bash
   spack load capio
   capio_server --help
   ```

### Available Spack Variants (`2.0.0-alpha.1+`)

| Variant         | Default   | Description                                                           |
|-----------------|-----------|-----------------------------------------------------------------------|
| `build_type`    | `Release` | CMake build type (`Debug`, `Release`, `RelWithDebInfo`, `MinSizeRel`) |
| `mpi`           | `True`    | Enable MPI server backends (`mpi` and `mpisync`)                      |
| `server`        | `True`    | Build `capio_server`                                                  |
| `posix`         | `True`    | Build `libcapio_posix.so` and `libcapio_posix_fs.so`                  |
| `memory_checks` | `full`    | Server node memory checks (`full`, `fast`, `none`)                    |
| `log`           | `False`   | Enable CAPIO logger (requires `build_type=Debug`)                     |
| `tests`         | `False`   | Build CAPIO test suite                                                |

---

## EasyBuild / EESSI

The EasyBuild easyconfig (`gompi/2026.1`, targeting EESSI `2026.06`) lives under [easybuild/easyconfigs/c/CAPIO/](easybuild/easyconfigs/c/CAPIO/).

Quick local check/build with EasyBuild:

```bash
eb --check-style easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
```

Or inside an initialized EESSI `2026.06` environment (from the repository root):

```bash
export EESSI_USER_INSTALL="$HOME/eessi-user"
mkdir -p "$EESSI_USER_INSTALL"
module load EESSI-extend
eb --robot easybuild/easyconfigs/c/CAPIO/CAPIO-2.0.0-alpha.1-gompi-2026.1.eb
```

See [easybuild/README.md](easybuild/README.md) for complete EasyBuild & EESSI testing instructions and steps to submit PRs to `easybuilders/easybuild-easyconfigs` and `EESSI/software-layer`.
