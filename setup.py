#!/usr/bin/env python3
"""
TMOE Modern - Terminal Manager Of Environments
Modernized version optimized for Android/Termux

Author: MiniMax Agent
Version: 2.0.0
Date: 2025-09-23
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="tmoe-modern",
    version="2.0.0",
    author="MiniMax Agent",
    author_email="agent@minimax.chat",
    description="Modern Terminal Manager Of Environments for Android/Termux",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/minimax/tmoe-modern",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: Apache Software License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: System :: Systems Administration",
        "Topic :: Terminals",
    ],
    python_requires=">=3.9",
    install_requires=[
        "rich>=13.0.0",
        "click>=8.0.0",
        "PyYAML>=6.0",
        "psutil>=5.9.0",
        "requests>=2.28.0",
        "aiofiles>=22.1.0",
        "asyncio-mqtt>=0.11.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "flake8>=5.0.0",
            "mypy>=0.991",
        ],
    },
    entry_points={
        "console_scripts": [
            "tmoe=tmoe_modern.cli:main",
            "tmoe-manager=tmoe_modern.ui.manager:main",
            "tmoe-container=tmoe_modern.core.container_manager:main",
        ],
    },
    include_package_data=True,
    package_data={
        "tmoe_modern": [
            "config/*.yaml",
            "containers/*.json",
            "scripts/*.sh",
        ],
    },
)
