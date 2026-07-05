from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg_control = get_package_share_directory('drone_control')

    return LaunchDescription([
        # State publisher
        Node(
            package='drone_control',
            executable='drone_state_publisher',
            name='drone_state_publisher',
            output='screen'
        ),

        # Control stack
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(pkg_control, 'launch', 'control.launch.py')
            )
        ),
    ])
