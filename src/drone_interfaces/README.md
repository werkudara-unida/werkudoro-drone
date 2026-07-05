# drone_interfaces

Custom ROS 2 messages, services, and actions.

## Architecture

```
MotorCommand.msg    → Motor plugin (RPM control)
DroneState.msg      → State publisher (all sensors + pose)
Waypoint.msg        → Navigation (single waypoint)
Mission.msg         → Navigation (waypoint collection)
SetMode.srv         → Flight mode switching
SetAltitude.srv     → Altitude control
ExecuteMission.action → Mission execution
```

## Dependencies

- std_msgs
- geometry_msgs
- action_msgs

## Usage

```bash
colcon build --packages-select drone_interfaces
source install/setup.bash
```

## Known Issues

- None

## Future Work

- Add battery status message
- Add wind disturbance message
- Add geofence message
