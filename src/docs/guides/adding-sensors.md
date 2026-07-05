# Adding Sensors

## Adding a New Sensor to URDF

1. Create xacro file in `drone_description/urdf/components/`:

```xml
<?xml version="1.0"?>
<robot xmlns:xacro="http://www.ros.org/wiki/xacro">
  <xacro:macro name="my_sensor" params="prefix parent">
    <link name="${prefix}link">
      <visual>
        <geometry>
          <box size="0.02 0.02 0.01"/>
        </geometry>
      </visual>
      <inertial>
        <mass value="0.01"/>
        <inertia ixx="0.000001" ixy="0" ixz="0"
                 iyy="0.000001" iyz="0" izz="0.000001"/>
      </inertial>
    </link>

    <joint name="${prefix}joint" type="fixed">
      <parent link="${parent}"/>
      <child link="${prefix}link"/>
      <origin xyz="0 0 0.03" rpy="0 0 0"/>
    </joint>

    <gazebo reference="${prefix}link">
      <sensor name="my_sensor" type="sensor_type">
        <always_on>true</always_on>
        <update_rate>10</update_rate>
        <topic>my_sensor_topic</topic>
      </sensor>
    </gazebo>
  </xacro:macro>
</robot>
```

2. Include in `drone.urdf.xacro`
3. Add Gazebo-ROS bridge topic in `sim.launch.py`

## Sensor Types

| Type | Message Type | Use Case |
|------|-------------|----------|
| `imu` | `sensor_msgs/Imu` | Orientation, acceleration |
| `gps` | `sensor_msgs/NavSatFix` | Position |
| `camera` | `sensor_msgs/Image` | Vision |
| `gpu_lidar` | `sensor_msgs/LaserScan` | Obstacle detection |
| `ray` | `sensor_msgs/LaserScan` | Altitude |
| `sonar` | `sensor_msgs/Range` | Proximity |

## Adding Bridge Topic

In `sim.launch.py`, add to gz_bridge arguments:

```python
'/my_sensor_topic@sensor_msgs/msg/MessageType@gz.msgs.GzType',
```
