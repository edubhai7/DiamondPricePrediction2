from setuptools import find_packages, setup
from typing import List

HYPEN_E_DOT = '-e .'

def get_requirements(file_path: str) -> List[str]:
    """
    Read requirements.txt and return a list of non-empty, non-comment requirement strings.
    """
    requirements: List[str] = []
    with open(file_path, 'r', encoding='utf-8') as file_obj:
        for line in file_obj:
            req = line.strip()
            # skip blank lines and comments
            if not req or req.startswith('#'):
                continue
            requirements.append(req)
        
        if HYPEN_E_DOT in  requirements:
            requirements.remove(HYPEN_E_DOT)

    return requirements

setup(
    name='DiamondPricePrediction',
    version='0.0.1',
    author='krish',
    author_email='krish.naik@pw.live',
    description='Diamond price prediction project',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
    python_requires='>=3.8',
)
