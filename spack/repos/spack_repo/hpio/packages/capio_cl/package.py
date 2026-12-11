# Copyright High-Performance IO Organization.
#
# SPDX-License-Identifier: MIT

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class CapioCl(CMakePackage):
    """CAPIO-CL (Cross-Application Programmable I/O Coordination Language).
    Enables annotating file-based workflow data dependencies with
    synchronization semantics for files and directories.
    """

    homepage = "https://capio.hpc4ai.it/docs/coord-language/"
    url = "https://github.com/High-Performance-IO/CAPIO-CL/archive/refs/tags/v2.1.1.tar.gz"
    git = "https://github.com/High-Performance-IO/CAPIO-CL.git"

    maintainers("marcoSanti", "GlassOfWhiskey")
    license("MIT")

    # Branches
    version("main", branch="main")

    # Releases
    version(
        "2.2.0",
        sha256="3d2b6080080f67d05b5be1261b49b7dd9db4381d91da7901dbf3c45376f71a68",
    )
    version(
        "2.1.1",
        sha256="414b324898d348047eef41765f9a4bfbaaf880436cbcfcfbf8fdaaa1358c29bb",
    )
    version(
        "2.1.0",
        sha256="c27a5ec3107a051a9742a823ddd79e8fb9580d288e7d7feb6c84fab6fa09a8db",
    )
    version(
        "2.0.3",
        sha256="dbc31963dcf4bf41ba006b762c8c865d2d4a5216d308de42e63c2b2023fb8d06",
    )

    # Variants
    variant("tests", default=False, description="Build CAPIO-CL test suite")
    variant(
        "python",
        default=False,
        description="Build Python bindings for CAPIO-CL",
    )
    variant(
        "protobuf",
        default=False,
        description="Enable Google Protobuf logging component in CALF",
    )

    # Dependencies
    depends_on("cxx", type="build")
    depends_on("cmake@3.15:", type="build")
    depends_on("git", type="build")
    depends_on("calf@0.3.2:", when="@2.1.1:", type=("build", "link"))
    depends_on("calf@0.3.2: +protobuf", when="@2.1.1: +protobuf", type=("build", "link"))
    depends_on("calf@0.3.2:", when="@main", type=("build", "link"))
    depends_on("calf@0.3.2: +protobuf", when="@main +protobuf", type=("build", "link"))
    depends_on("curl", when="+tests", type=("build", "link"))
    depends_on("python@3.10:", when="+python", type=("build", "run", "link"))
    depends_on("protobuf", when="+protobuf", type=("build", "link"))

    def url_for_version(self, version) -> str:
        return (
            f"https://github.com/High-Performance-IO/CAPIO-CL/"
            f"archive/refs/tags/v{version}.tar.gz"
        )

    def cmake_args(self) -> List[str]:
        args = [
            self.define_from_variant("CAPIO_CL_BUILD_TESTS", "tests"),
            self.define_from_variant("BUILD_PYTHON_BINDINGS", "python"),
            self.define_from_variant("CALF_PROTOBUF", "protobuf"),
        ]
        if self.spec.satisfies("@2.1.1:") or self.spec.satisfies("@main"):
            args.append(self.define("CAPIO_CL_INSTALL", True))
        return args
