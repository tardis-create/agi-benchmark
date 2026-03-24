# AGI Benchmark Package

from setuptools import setup, find_packages

setup(
    name='agi-benchmark',
    version='0.1.0',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    install_requires=[
        'numpy>=1.24.0',
        'pandas>=2.0.0',
        'scikit-learn>=1.3.0',
        'torch>=2.0.0',
        'transformers>=4.30.0',
        'datasets>=2.12.0',
        'tqdm>=4.65.0',
        'pyyaml>=6.0',
    ],
    python_requires='>=3.11',
)
