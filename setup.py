import os
import sys
from setuptools import Extension, setup

if os.name == "nt":
    extra_compile_args = ["/O2", "/std:c++17", "/GL"]
    extra_link_args = ["/LTCG"]
elif sys.platform == "darwin":
    extra_compile_args = [
        "-O3",
        "-std=c++17",
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
        "-fno-ident",
        "-Wno-unused-function",
        "-Wno-unreachable-code",
    ]
    extra_link_args = []
else:
    extra_compile_args = [
        "-O3",
        "-std=c++17",
        "-fvisibility=hidden",
        "-fvisibility-inlines-hidden",
        "-fno-rtti",
        "-fno-ident",
        "-Wno-unused-function",
        "-Wno-unreachable-code",
    ]
    extra_link_args = ["-s"]

ext_modules = [
    Extension(
        name="botprsocial",
        sources=["botprsocial.cpp"],
        language="c++",
        include_dirs=["."],
        extra_compile_args=extra_compile_args,
        extra_link_args=extra_link_args,
    )
]

setup(
    name="botprsocial",
    version="4.1.0",
    ext_modules=ext_modules,
)
