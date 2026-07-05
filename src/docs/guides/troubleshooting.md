# Troubleshooting

## Build Errors

### "Package not found"
```bash
# Build interfaces first
colcon build --packages-select drone_interfaces
source install/setup.bash
```

### "Could not find ROS 2"
```bash
source /opt/ros/jazzy/setup.bash
```

### "xacro not found"
```bash
sudo apt install xacro
```

## Gazebo Errors

### "Failed to spawn"
- Check URDF for errors: `xacro drone.urdf.xacro`
- Check Gazebo is running: `gz sim -l`

### "No topics from Gazebo"
- Check gz_bridge is running
- Check topic names match

### "Physics not working"
- Check motor plugin is loaded
- Check `/motor_command` topic has data

## Control Issues

### "Drone oscillates"
- Reduce PID gains (see [PID Tuning](tuning-pid.md))
- Start with lower kp

### "Drone drifts"
- Increase ki slightly
- Check for sensor noise

### "Drone doesn't respond"
- Check `/motor_command` topic
- Check motor plugin is active
- Verify drone is armed

## Performance

### "Gazebo is slow"
- Use `--headless` mode: `gz sim -s`
- Reduce physics update rate
- Close other applications

### "High CPU usage"
- Reduce sensor update rates
- Disable unused sensors
