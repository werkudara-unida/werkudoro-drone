from launch import LaunchDescription
from launch.actions import (
    DeclareLaunchArgument,
    IncludeLaunchDescription,
    ExecuteProcess,
    RegisterEventHandler,
)
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration, Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue
from ament_index_python.packages import get_package_share_directory
import os


def generate_launch_description():
    pkg_drone_desc = get_package_share_directory('drone_description')
    pkg_drone_gazebo = get_package_share_directory('drone_gazebo')

    world_arg = DeclareLaunchArgument(
        'world',
        default_value=os.path.join(pkg_drone_gazebo, 'worlds', 'empty.sdf'),
        description='Gazebo world file'
    )

    # Robot description from xacro
    xacro_file = os.path.join(pkg_drone_desc, 'urdf', 'drone.urdf.xacro')
    robot_description = ParameterValue(
        Command(['xacro ', xacro_file]),
        value_type=str
    )

    # Robot state publisher
    robot_state_pub = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_description}],
        output='screen'
    )

    # Gazebo server (headless by default)
    gazebo_server = ExecuteProcess(
        cmd=['gz', 'sim', '-s', LaunchConfiguration('world'), '-r'],
        output='screen'
    )

    # Gazebo client (GUI)
    gazebo_client = ExecuteProcess(
        cmd=['gz', 'sim', '-g'],
        output='screen'
    )

    # Spawn drone in Gazebo
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-topic', 'robot_description',
            '-name', 'drone',
            '-z', '0.5',
        ],
        output='screen'
    )

    # Bridge Gazebo ↔ ROS 2
    gz_bridge = Node(
        package='ros_gz_bridge',
        executable='parameter_bridge',
        arguments=[
            '/imu@sensor_msgs/msg/Imu@gz.msgs.IMU',
            '/gps@sensor_msgs/msg/NavSatFix@gz.msgs.NavSat',
            '/camera/image_raw@sensor_msgs/msg/Image@gz.msgs.Image',
            '/lidar@sensor_msgs/msg/LaserScan@gz.msgs.LaserScan',
        ],
        output='screen'
    )

    return LaunchDescription([
        world_arg,
        robot_state_pub,
        gazebo_server,
        RegisterEventHandler(
            OnProcessExit(
                target_action=gazebo_server,
                on_exit=[gazebo_client]
            )
        ),
        spawn_entity,
        gz_bridge,
    ])
