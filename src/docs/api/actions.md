# Actions Reference

## ExecuteMission

Execute a mission (sequence of waypoints).

```action
# Goal
drone_interfaces/Mission mission

# Result
bool success
string message

# Feedback
int32 current_waypoint
int32 total_waypoints
string status
```

**Example:**
```bash
ros2 action send_action /execute_mission \
    drone_interfaces/action/ExecuteMission \
    "{mission: {mission_id: 'test', mission_name: 'Test', waypoints: [{latitude: 5.0, longitude: 0.0, altitude: 3.0, yaw: 0.0, hold_time: 2.0, acceptance_radius: 0.5, action: 0}]}}"
```

**Monitor feedback:**
```bash
ros2 action monitor /execute_mission
```

**Cancel:**
```bash
ros2 action cancel /execute_mission
```
