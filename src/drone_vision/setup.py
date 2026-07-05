from setuptools import setup, find_packages

setup(
    name='drone_vision',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='drone',
    maintainer_email='dev@drone.local',
    description='Camera and OpenCV vision processing',
    license='MIT',
    entry_points={
        'console_scripts': [
            'camera_node = drone_vision.camera_node:main',
        ],
    },
)
