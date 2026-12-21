from pathlib import Path
from typing import List
from setuptools import find_packages, setup

HYPHEN_E_DOT = "-e ."


def get_requirements(file_path: str) -> List[str]:
    """Return the list of requirements from a requirements file."""
    requirements: List[str] = []
    path = Path(file_path)
    with path.open("r", encoding="utf-8") as file_obj:
        for line in file_obj:
            req = line.strip()
            if not req or req.startswith("#") or req == HYPHEN_E_DOT:
                continue
            requirements.append(req)
    return requirements


setup(
    name="mlproject",
    version="0.0.1",
    author="Aravinth",
    author_email="aravinthbalasubramanian07@gmail.com",
    packages=find_packages(),
    install_requires=get_requirements("requirements.txt"),
)