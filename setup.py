from setuptools import setup, find_packages

setup(
    name="af_db_interface_teach",
    version="0.1.0",
    author="Abbas Faramarzi",
    author_email="abbasfaramarzi@068gmail.com",
    description="Excel export and versioned JSON for SQLite databases, combining af_db_teach and af_json_teach",
    long_description=open("README.md", encoding="utf-8").read(),
    long_description_content_type="text/markdown",
    url="https://github.com/abbasfaramarzi/af_db_interface_teach",
    packages=find_packages(),
    install_requires=[
        "af_db_teach>=0.1.0",
        "af_json_teach>=0.1.0",
        "pandas>=1.3.0",
        "openpyxl>=3.0.0",
    ],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.6",
)