from setuptools import setup, Extension
from Cython.Build import cythonize
import numpy
files = [
        Extension("convolution_filters",["convolution_filters.py"]),
        Extension("fourier_filters",["fourier_filters.py"]),
        Extension("grayscale",["grayscale.py"]),
        Extension("scale",["scale.py"])
]


setup(
    ext_modules=cythonize(
        files,
        compiler_directives={"language_level": "3"},
    )
)
