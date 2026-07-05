from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg_gazebo = get_package_share_directory('drone_gazebo')
    pkg_control = get_package_share_directory('drone_control')
    pkg_bringup = get_package_share_directory('drone_bringup')

    world_arg = DeclareLaunchArgument(
        'world',
        default_value=os.path.join(pkg_gazebo, 'worlds', 'empty.sdf')
    )

    # Gazebo + spawn
    sim_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo, 'launch', 'sim.launch.py')
        ),
        launch_arguments={'world': LaunchConfiguration('world')}.items()
    )

    # Control stack
    control_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_control, 'launch', 'control.launch.py')
        )
    )

    # State publisher
    state_pub = Node(
        package='drone_control',
        executable='drone_state_publisher',
        name='drone_state_publisher',
        output='screen'
    )

    return LaunchDescription([
        world_arg,
        sim_launch,
        control_launch,
        state_pub,
    ])
