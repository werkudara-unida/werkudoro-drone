# drone_control

PID controllers and motor mixer.

## Nodes

### altitude_controller

Maintains target altitude using PID.

| Topic | Type | Direction |
|-------|------|-----------|
| `/drone_state` | DroneState | Subscribe |
| `/target_pose` | PoseStamped | Subscribe |
| `/motor_command` | MotorCommand | Publish |

### attitude_controller

Maintains roll, pitch, yaw using 3 PIDs.

| Topic | Type | Direction |
|-------|------|-----------|
| `/drone_state` | DroneState | Subscribe |
| `/attitude_command` | TwistStamped | Subscribe |
| `/motor_command` | MotorCommand | Publish |

### position_controller

Maintains XYZ position using PIDs → converts to tilt angles.

| Topic | Type | Direction |
|-------|------|-----------|
| `/drone_state` | DroneState | Subscribe |
| `/target_position` | PoseStamped | Subscribe |
| `/attitude_command` | TwistStamped | Publish |

### command_node

Keyboard teleop for manual control.

| Topic/Service | Type | Direction |
|---------------|------|-----------|
| `/attitude_command` | TwistStamped | Publish |
| `/target_position` | PoseStamped | Publish |
| `/set_mode` | SetMode | Service |
| `/set_altitude` | SetAltitude | Service |

## PID Tuning

See [PID Tuning Guide](../guides/tuning-pid.md).

## Files

```
drone_control/
├── pid.py                  # PID controller class
├── mixer.py                # Motor mixer
├── altitude_controller.py  # Altitude PID node
├── attitude_controller.py  # Roll/Pitch/Yaw PID node
├── position_controller.py  # XYZ position PID node
└── command_node.py         # Keyboard control
```
