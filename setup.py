from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="luosimao-sms",
    version="0.1.0",
    author="Jichen",
    author_email="jichen@luosimao.com",
    description="A Python SDK for Luosimao SMS API",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/luosimao-oss/sms-python",
    license="MIT",
    keywords=["sms", "luosimao", "短信", "验证码", "触发短信", "batch-sms"],
    packages=find_packages(exclude=["tests*"]),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Communications :: Telephony",
    ],
    python_requires='>=3.6',
    install_requires=[
        "requests>=2.20.0",
        "urllib3>=1.26.0"
    ],
    extras_require={
        "dev": [
            "pytest>=6.0.0",
            "responses>=0.13.0"
        ]
    }
)