from setuptools import setup, find_packages

setup(
    name='drone_navigation',
    version='0.1.0',
    packages=find_packages(),
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='drone',
    maintainer_email='dev@drone.local',
    description='Waypoint navigation and mission execution',
    license='MIT',
    entry_points={
        'console_scripts': [
            'waypoint_node = drone_navigation.waypoint_node:main',
            'mission_node = drone_navigation.mission_node:main',
            'obstacle_avoidance = drone_navigation.obstacle_avoidance:main',
        ],
    },
)
