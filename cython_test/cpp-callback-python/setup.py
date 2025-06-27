from setuptools import setup, Extension
from Cython.Build import cythonize

extensions = [
    Extension(
        "callback",
        ["callback.pyx", "callback_impl.cpp"],
        language="c++",
        extra_compile_args=["-std=c++11"]
    )
]

setup(
    name="callback_demo",
    ext_modules=cythonize(extensions)
)