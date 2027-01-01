from setuptools import setup, find_packages
import os

version = '1.2.2.dev0'

setup(name='captionstransformer',
      version=version,
      description="A set of tools (API + script) to read, write and transform captions from/to many formats",
      long_description=open("README.rst").read() + "\n" +
                       open(os.path.join("docs", "HISTORY.txt")).read(),
      classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Programming Language :: Python :: 3.13",
        "Operating System :: OS Independent",
        "License :: OSI Approved :: GNU General Public License (GPL)",
      ],
      keywords='caption subtitle',
      author='JeanMichel FRANCOIS aka toutpt',
      author_email='toutpt@gmail.com',
      url='https://github.com/toutpt/captionstranformer',
      license='GPL',
      packages=find_packages(exclude=['ez_setup']),
      include_package_data=True,
      zip_safe=False,
      python_requires='>=3.9',
      install_requires=[
          'setuptools==84.2.1',
          'beautifulsoup4==4.15.0',
          'lxml==6.1.1',
      ],
      extras_require={'test': ['coverage==7.13.4']},
      )
