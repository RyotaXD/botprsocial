import os
import shutil
import subprocess
from setuptools import Extension, setup
from setuptools.command.build_ext import build_ext


class CustomBuildExt(build_ext):
    def run(self) -> None:
        super().run()
        strip_bin = shutil.which("strip")
        if strip_bin:
            for ext_path in self.get_outputs():
                if os.path.exists(ext_path):
                    subprocess.run(
                        [strip_bin, "--strip-all", ext_path],
                        stdout=subprocess.DEVNULL,
                        stderr=subprocess.DEVNULL,
                    )


ext_modules = [
    Extension(
        name="botprsocial",
        sources=["botprsocial.c"],
        extra_compile_args=["-O3", "-fvisibility=hidden"],
    )
]

setup(
    name="botprsocial",
    version="2.6",
    ext_modules=ext_modules,
    cmdclass={"build_ext": CustomBuildExt},
)
  
