from setuptools import setup, find_packages

setup(
    name='drone_ai',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='drone',
    maintainer_email='dev@drone.local',
    description='TFLite AI inference for drone',
    license='MIT',
    entry_points={
        'console_scripts': [
            'detector_node = drone_ai.detector_node:main',
        ],
    },
)
