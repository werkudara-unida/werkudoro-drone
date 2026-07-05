# drone_description

URDF/Xacro drone model with sensors.

## Architecture

```
drone.urdf.xacro → Main model (assembles all components)
components/      → Individual parts (frame, arm, motor, prop, sensors)
config/          → Physical parameters
```

## Dependencies

- xacro
- robot_state_publisher
- joint_state_publisher

## Usage

```bash
# View in RViz
ros2 launch robot_state_publisher robot_state_publisher.launch.py \
    robot_description:=$(xacro $(ros2 pkg prefix drone_description)/urdf/drone.urdf.xacro)
```

## Known Issues

- Propeller visualization doesn't spin in RViz (only in Gazebo)

## Future Work

- Add landing gear
- Add battery visual
- Add LED indicators
