from setuptools import setup, find_packages


def get_requirements(path):
    with open(path) as f:
        lines = [line.strip() for line in f]
    return [line for line in lines if line and not line.startswith("-e")]


setup(
    name="world_economy_regression",
    version="0.1.0",
    author="Sasha",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)