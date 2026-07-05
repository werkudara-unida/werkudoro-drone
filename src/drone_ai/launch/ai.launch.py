from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg = get_package_share_directory('drone_ai')
    config_file = os.path.join(pkg, 'config', 'ai_params.yaml')

    return LaunchDescription([
        DeclareLaunchArgument('config_file', default_value=config_file),
        Node(
            package='drone_ai',
            executable='detector_node',
            name='detector_node',
            output='screen',
            parameters=[LaunchConfiguration('config_file')]
        ),
    ])
