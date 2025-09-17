from setuptools import setup, find_packages

setup(
    name="cleancache",
    version="0.1.0",
    author="raya ananta",
    author_email="rraya1303@gmail.com",
    description="Tool CLI untuk scan dan membersihkan cache di Linux/Windows dengan mudah",
    long_description=open("README.md", "r", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/Rryannta/cleancache",
    packages=find_packages(),
    install_requires=[
        "typer>=0.17.4",
        "rich>=14.1.0"
    ],
    entry_points={
        "console_scripts": [
            "cleancache=cleancache.cli:app",
        ]
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.7",
)
