# Copyright High-Performance IO Organization.
#
# SPDX-License-Identifier: MIT

from spack_repo.builtin.build_systems import cmake
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Calf(CMakePackage):
    """CALF (CAPIO Logging Facility).
    A structured, header-only C++17 logging library for the CAPIO ecosystem
    supporting Perfetto (Protobuf) and JSON trace formats.
    """

    homepage = "https://github.com/High-Performance-IO/calf"
    url = "https://github.com/High-Performance-IO/calf/archive/refs/tags/v0.3.2.tar.gz"
    git = "https://github.com/High-Performance-IO/calf.git"

    maintainers("marcoSanti", "GlassOfWhiskey")
    license("MIT")

    # Branches
    version("main", branch="main")

    # Releases
    version(
        "0.3.2",
        sha256="cd106d0f15571536613b3d10210e878a3869073f38a6f58af2b60c5c3ebc1de7",
    )
    version(
        "0.3.1",
        sha256="b1f2f427b995ae8c8339aa1069286f77355713b602c2e5e4191180388076be9c",
    )
    version(
        "0.3.0",
        sha256="2e4cae8467a4d11f3a4e785f3c08efd60d1e394a13d2a4b4d5366b5eb7b054fe",
    )

    # Variants
    variant(
        "log",
        default=True,
        description="Enable CALF logging globally by default",
    )
    variant(
        "protobuf",
        default=False,
        description="Enable Google Protobuf C++ logging component",
    )
    variant("tests", default=False, description="Enable CALF unit tests")
    variant(
        "python",
        default=False,
        description="Build Python bindings for CALF",
    )

    # Dependencies
    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("git", type="build", when="+tests")
    depends_on("git", type="build", when="+python")
    depends_on("protobuf", when="+protobuf", type=("build", "link"))
    depends_on("python@3.10:", when="+python", type=("build", "run", "link"))

    def url_for_version(self, version) -> str:
        return (
            f"https://github.com/High-Performance-IO/calf/"
            f"archive/refs/tags/v{version}.tar.gz"
        )

    def cmake_args(self) -> List[str]:
        args = [
            self.define_from_variant("CALF_LOG", "log"),
            self.define_from_variant("CALF_PROTOBUF", "protobuf"),
            self.define("CALF_PROTOBUF_FETCH", False),
            self.define_from_variant("CALF_TESTS", "tests"),
            self.define_from_variant("CALF_BUILD_PYTHON_BINDINGS", "python"),
        ]
        if self.spec.satisfies("@0.3.2:") or self.spec.satisfies("@main"):
            args.append(self.define("CALF_INSTALL", True))
        return args

class CMakeBuilder(cmake.CMakeBuilder):
    def install(self, pkg, spec, prefix) -> None:
        if spec.satisfies("@:0.3.1"):
            with working_dir(pkg.stage.source_path):
                install_tree("calf", prefix.include.calf)
            if spec.satisfies("+python"):
                super().install(pkg, spec, prefix)
        else:
            super().install(pkg, spec, prefix)
