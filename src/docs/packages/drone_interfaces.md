# drone_interfaces

Custom ROS 2 messages, services, and actions for the drone project.

## Messages

| Message | Fields | Description |
|---------|--------|-------------|
| `MotorCommand` | `motor{0-3}_rpm` | RPM commands for 4 motors |
| `DroneState` | `pose`, `velocity`, `motor_rpm`, `sensors`, `mode`, `armed` | Complete drone state |
| `Waypoint` | `lat`, `lon`, `alt`, `yaw`, `hold_time`, `acceptance_radius`, `action` | Single waypoint |
| `Mission` | `mission_id`, `mission_name`, `waypoints[]` | Collection of waypoints |

## Services

| Service | Request | Response | Description |
|---------|---------|----------|-------------|
| `SetMode` | `mode` | `success`, `message` | Switch flight mode |
| `SetAltitude` | `altitude` | `success`, `message` | Set target altitude |

## Actions

| Action | Goal | Result | Feedback | Description |
|--------|------|--------|----------|-------------|
| `ExecuteMission` | `mission` | `success`, `message` | `current_waypoint`, `total_waypoints`, `status` | Execute a mission |

## Flight Modes

| Mode | Value | Description |
|------|-------|-------------|
| `MANUAL` | 0 | Direct motor control |
| `ALTITUDE_HOLD` | 1 | Maintain altitude |
| `POSITION` | 2 | Maintain XYZ position |
| `MISSION` | 3 | Follow waypoints |

## Usage

```python
from drone_interfaces.msg import MotorCommand, DroneState
from drone_interfaces.srv import SetMode
from drone_interfaces.action import ExecuteMission
```
