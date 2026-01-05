from setuptools import setup

setup(
  name="csvparse",
  version="1.0.0",
  description="Parse CSV files into a dictionary",
  url="https://github.com/swilshin/csvparse",
  author="Simon Wilshin",
  author_email="swilshin@gmail.com",
  license="GNU General Public License v3.0",
  packages=['csvparse'],
  install_requires=["numpy>=2.3.4"],
  classifiers=[
    'Development Status :: 5 - Production/Stable',
    'Intended Audience :: Science/Research',
    'Programming Language :: Python :: 3'
  ]
)
