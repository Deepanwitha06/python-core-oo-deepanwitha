from setuptools import setup, find_packages

setup(
    name="legacy-sdk",
    version="1.1",
    packages=find_packages(),
    install_requires=[
        "urllib3>=2"
    ],
)