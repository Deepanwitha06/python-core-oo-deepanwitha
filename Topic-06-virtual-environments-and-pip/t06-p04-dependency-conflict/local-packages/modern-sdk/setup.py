from setuptools import setup, find_packages

setup(
    name="modern-sdk",
    version="1.0",
    packages=find_packages(),
    install_requires=[
        "urllib3>=2"
    ],
)