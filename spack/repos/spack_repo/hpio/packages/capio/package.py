# Copyright High-Performance IO Organization.
#
# SPDX-License-Identifier: MIT

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Capio(CMakePackage):
    """CAPIO (Cross-Application Programmable I/O).
    Transparently inject streaming capabilities to
    legacy file-based workflows!
    """

    homepage = "https://capio.hpc4ai.it"
    url = "https://github.com/High-Performance-IO/capio/archive/refs/tags/2.0.0-alpha.1.tar.gz"
    git = "https://github.com/High-Performance-IO/capio.git"

    maintainers("marcoSanti", "GlassOfWhiskey")
    license("MIT")

    # Branches
    version("master", branch="master")

    # Pre-releases
    version(
        "2.0.0-alpha.1",
        sha256="4a2d45f7265054194205c6a2281db3df7332a35cde175d6c030309e2d945d5b4",
    )

    # Releases
    version(
        "1.0.0",
        sha256="b0d7378577b2d06e432ffb09fe7cbb5f7c579626feab2cf9de56bf22a5d13303",
    )

    # Variants
    variant(
        "log",
        default=False,
        description="Enable CAPIO logger (requires build_type=Debug)",
    )
    variant("tests", default=False, description="Build CAPIO test suite")
    variant("mpi", default=True, description="Enable MPI server backends")
    variant(
        "server",
        default=True,
        when="@2.0.0-alpha.1:",
        description="Build CAPIO server component",
    )
    variant(
        "posix",
        default=True,
        when="@2.0.0-alpha.1:",
        description="Build CAPIO POSIX client component",
    )
    variant(
        "memory_checks",
        default="full",
        values=("full", "fast", "none"),
        multi=False,
        when="@2.0.0-alpha.1:",
        description="Memory checks for CapioFile buffers",
    )

    # Dependencies
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("git", type="build")
    depends_on("pkgconfig", type="build", when="@1.0.0")
    depends_on("capstone@4.0.2", when="@1.0.0", type=("build", "run", "link"))
    depends_on("mpi", when="+mpi", type=("build", "run", "link"))
    depends_on("protobuf", when="@2.0.0-alpha.1: +log", type=("build", "link"))
    depends_on("calf@0.3.2:", when="@master", type=("build", "link"))
    depends_on("calf@0.3.2: +protobuf", when="@master +log", type=("build", "link"))
    depends_on("capio-cl@2.1.1:", when="@master", type=("build", "link"))

    # Requirements and conflicts
    requires("platform=linux", msg="CAPIO only supports Linux")
    requires(
        "build_type=Debug",
        when="+log",
        msg="CAPIO logger is only available when build_type=Debug",
    )
    conflicts(
        "target=aarch64:",
        when="@1.0.0",
        msg="CAPIO 1.0.0 is not supported on ARM64 architecture",
    )
    conflicts("~mpi", when="@1.0.0", msg="CAPIO 1.0.0 requires MPI")

    def url_for_version(self, version) -> str:
        return f"https://github.com/High-Performance-IO/capio/archive/refs/tags/{version}.tar.gz"

    def cmake_args(self) -> List[str]:
        args = [
            self.define_from_variant("CAPIO_LOG", "log"),
            self.define_from_variant("CAPIO_BUILD_TESTS", "tests"),
        ]

        if self.spec.satisfies("@2.0.0-alpha.1:"):
            args.extend(
                [
                    self.define_from_variant("CAPIO_BUILD_SERVER", "server"),
                    self.define_from_variant("CAPIO_BUILD_POSIX", "posix"),
                    self.define(
                        "CAPIO_MEMORY_CHECKS",
                        self.spec.variants["memory_checks"].value,
                    ),
                ]
            )
            if self.spec.satisfies("~mpi"):
                args.append(self.define("CMAKE_DISABLE_FIND_PACKAGE_MPI", True))
            if self.spec.satisfies("~log"):
                args.append(self.define("CALF_PROTOBUF", False))

        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        if os.path.isdir(self.prefix.lib):
            env.prepend_path("LD_LIBRARY_PATH", self.prefix.lib)
        if os.path.isdir(self.prefix.lib64):
            env.prepend_path("LD_LIBRARY_PATH", self.prefix.lib64)
        if self.spec.satisfies("^capstone"):
            env.prepend_path("LD_LIBRARY_PATH", self.spec["capstone"].prefix.lib)
