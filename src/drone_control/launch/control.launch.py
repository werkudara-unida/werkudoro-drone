from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    config_file = os.path.join(
        get_package_share_directory('drone_control'),
        'config', 'pid_params.yaml'
    )

    return LaunchDescription([
        DeclareLaunchArgument('config_file', default_value=config_file),

        Node(
            package='drone_control',
            executable='altitude_controller',
            name='altitude_controller',
            output='screen',
            parameters=[LaunchConfiguration('config_file')]
        ),
        Node(
            package='drone_control',
            executable='attitude_controller',
            name='attitude_controller',
            output='screen',
            parameters=[LaunchConfiguration('config_file')]
        ),
        Node(
            package='drone_control',
            executable='position_controller',
            name='position_controller',
            output='screen',
            parameters=[LaunchConfiguration('config_file')]
        ),
    ])
