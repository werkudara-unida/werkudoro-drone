from setuptools import setup, find_packages

setup(
    name='drone_control',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='drone',
    maintainer_email='dev@drone.local',
    description='PID controllers and motor mixer',
    license='MIT',
    entry_points={
        'console_scripts': [
            'altitude_controller = drone_control.altitude_controller:main',
            'attitude_controller = drone_control.attitude_controller:main',
            'position_controller = drone_control.position_controller:main',
            'command_node = drone_control.command_node:main',
            'drone_state_publisher = drone_control.drone_state_publisher:main',
        ],
    },
)
