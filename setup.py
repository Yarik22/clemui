from setuptools import setup

setup(
    packages=["clemui", "clemui.widgets"],
    package_dir={
        "clemui": ".",
        "clemui.widgets": "widgets",
    },
    exclude_package_data={
        "clemui": ["setup.py", "pyproject.toml", ".gitignore"],
    },
)
