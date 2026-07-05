# drone_bringup

System startup and launch configurations.

## Architecture

```
bringup.launch.py → Full system (Gazebo + Control)
sensors.launch.py → Sensor nodes only
```

## Dependencies

- drone_gazebo
- drone_control
- drone_description

## Usage

```bash
ros2 launch drone_bringup bringup.launch.py
```

## Known Issues

- None

## Future Work

- Add diagnostic launch
- Add logging configuration
- Add health monitoring
