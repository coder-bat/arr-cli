from setuptools import setup, find_namespace_packages

setup(
    name="cli-anything-sonarr",
    version="1.0.0",
    description="CLI harness for Sonarr - manage TV series from the command line",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    install_requires=[
        "click>=8.0.0",
        "prompt-toolkit>=3.0.0",
        "requests>=2.28.0",
    ],
    entry_points={
        "console_scripts": [
            "cli-anything-sonarr=cli_anything.sonarr.sonarr_cli:main",
        ],
    },
    package_data={
        "cli_anything.sonarr": ["skills/*.md"],
    },
    include_package_data=True,
    python_requires=">=3.10",
)
