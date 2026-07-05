# drone_gazebo

Gazebo worlds and simulation launch files.

## Worlds

| World | Description |
|-------|-------------|
| `empty.sdf` | Empty world with ground plane |
| `outdoor.sdf` | Outdoor world with buildings and trees |

## Launch Files

### sim.launch.py

Main simulation launch. Starts:
1. Gazebo server
2. Gazebo client (GUI)
3. Robot state publisher
4. Spawn drone
5. Gazebo-ROS bridge

**Arguments:**
| Argument | Default | Description |
|----------|---------|-------------|
| `world` | `empty.sdf` | World file |

### spawn_drone.launch.py

Spawn drone in existing Gazebo instance.

## Gazebo-ROS Bridge

Topics bridged:
| Gazebo Topic | ROS 2 Topic | Type |
|--------------|-------------|------|
| `/imu` | `/imu` | `sensor_msgs/Imu` |
| `/gps` | `/gps` | `sensor_msgs/NavSatFix` |
| `/camera/image_raw` | `/camera/image_raw` | `sensor_msgs/Image` |
| `/lidar` | `/lidar` | `sensor_msgs/LaserScan` |
