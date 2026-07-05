# drone_plugins

C++ Gazebo plugins for motor control and physics.

## Architecture

```
motor_plugin.cpp   → RPM commands → force/torque
physics_plugin.cpp → Drag, ground effect
```

## Dependencies

- gz-sim8, gz-transport8, gz-common5, gz-math7
- rclcpp
- drone_interfaces

## Build

```bash
colcon build --packages-select drone_plugins
```

## Known Issues

- Ground effect is placeholder only

## Future Work

- Add wind disturbance
- Add motor failure simulation
- Add blade flapping model
