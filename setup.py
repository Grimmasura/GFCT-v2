"""
GFCT v2.0 Setup Configuration
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="gfct",
    version="2.0.0",
    author="Joshua Robert Humphrey",
    description="Governance Fragmentation & Coherence Test - A rigorous methodology for measuring meta-cognitive coherence in AI systems",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/GFCT-v2",
    packages=find_packages(include=["src", "src.*"]),
    python_requires=">=3.8",
    install_requires=[
        "openai>=1.0.0",
        "anthropic>=0.21.0",
        "google-generativeai>=0.3.0",
        "numpy>=1.24.0",
        "pandas>=2.0.0",
        "pydantic>=2.0.0",
        "nltk>=3.8.0",
        "scikit-learn>=1.3.0",
        "scipy>=1.11.0",
        "pyyaml>=6.0.0",
        "requests>=2.31.0",
        "httpx>=0.27.0",
        "aiohttp>=3.9.0",
        "tqdm>=4.66.0",
        "colorlog>=6.7.0",
        "python-dotenv>=1.0.0",
    ],
    extras_require={
        "dev": [
            "pytest>=8.0.0",
            "pytest-asyncio>=0.23.0",
            "pytest-cov>=4.1.0",
            "pytest-mock>=3.12.0",
            "black>=24.0.0",
            "flake8>=7.0.0",
            "mypy>=1.8.0",
            "pylint>=3.0.0",
        ],
        "docs": [
            "mkdocs>=1.5.0",
            "mkdocs-material>=9.5.0",
        ],
        "analysis": [
            "jupyter>=1.0.0",
            "matplotlib>=3.8.0",
            "seaborn>=0.13.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "gfct=src.test_harness:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: GNU General Public License v2 (GPLv2)",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    keywords="ai, testing, governance, coherence, fragmentation, meta-cognition, HFCTM",
    project_urls={
        "Documentation": "https://github.com/yourusername/GFCT-v2/docs",
        "Source": "https://github.com/yourusername/GFCT-v2",
        "Tracker": "https://github.com/yourusername/GFCT-v2/issues",
    },
)
