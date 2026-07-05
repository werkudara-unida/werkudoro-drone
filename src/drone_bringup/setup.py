from setuptools import setup, find_packages

setup(
    name='drone_bringup',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='drone',
    maintainer_email='dev@drone.local',
    description='Drone system startup launch files',
    license='MIT',
    entry_points={
        'console_scripts': [],
    },
)
