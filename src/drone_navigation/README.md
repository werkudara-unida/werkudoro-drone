# drone_navigation

Waypoint following, mission execution, obstacle avoidance.

## Architecture

```
Mission Executor → Waypoint Follower → Target Position
Obstacle Avoidance → Safety Layer → Attitude Command
```

## Dependencies

- rclpy
- geometry_msgs
- drone_interfaces
- drone_utils

## Usage

```bash
ros2 launch drone_navigation navigation.launch.py
```

## Known Issues

- Simple obstacle avoidance (reactive only)

## Future Work

- Add A* path planning
- Add RRT path planning
- Add multi-waypoint optimization
- Add geofence
