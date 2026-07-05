# Creating Missions

## Mission File Format

```yaml
mission_id: "mission_001"
mission_name: "Survey Flight"

waypoints:
  - latitude: 5.0        # X position (meters from spawn)
    longitude: 0.0        # Y position
    altitude: 3.0         # Z height
    yaw: 0.0              # Heading (radians)
    hold_time: 2.0        # Seconds to hold
    acceptance_radius: 0.5  # Meters to consider "reached"
    action: 0             # Action at waypoint
```

## Actions

| Value | Action |
|-------|--------|
| 0 | None |
| 1 | Take photo |
| 2 | Hover |
| 3 | Land |

## Running a Mission

```bash
# Via action client
ros2 action send_action /execute_mission drone_interfaces/action/ExecuteMission \
    "{mission: {mission_id: 'test', mission_name: 'Test', waypoints: [...]}}"
```

## Example: Square Pattern

```yaml
mission_id: "square"
mission_name: "Square Pattern"

waypoints:
  - latitude: 5.0
    longitude: 0.0
    altitude: 3.0
    yaw: 0.0
    hold_time: 2.0
    acceptance_radius: 0.5
    action: 0
  - latitude: 5.0
    longitude: 5.0
    altitude: 3.0
    yaw: 1.57
    hold_time: 2.0
    acceptance_radius: 0.5
    action: 0
  - latitude: 0.0
    longitude: 5.0
    altitude: 3.0
    yaw: 3.14
    hold_time: 2.0
    acceptance_radius: 0.5
    action: 0
  - latitude: 0.0
    longitude: 0.0
    altitude: 3.0
    yaw: 4.71
    hold_time: 2.0
    acceptance_radius: 0.5
    action: 0
```
