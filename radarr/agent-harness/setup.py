from setuptools import setup, find_namespace_packages

setup(
    name="cli-anything-radarr",
    version="1.0.0",
    description="CLI harness for Radarr - manage movies from the command line",
    packages=find_namespace_packages(include=["cli_anything.*"]),
    install_requires=[
        "click>=8.0.0",
        "prompt-toolkit>=3.0.0",
        "requests>=2.28.0",
    ],
    entry_points={
        "console_scripts": [
            "cli-anything-radarr=cli_anything.radarr.radarr_cli:main",
        ],
    },
    package_data={
        "cli_anything.radarr": ["skills/*.md"],
    },
    include_package_data=True,
    python_requires=">=3.10",
)
