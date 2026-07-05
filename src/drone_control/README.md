# drone_control

PID controllers and motor mixer.

## Architecture

```
Position Controller → Attitude Controller → Mixer → Motor Commands
     (XYZ)              (RPY)            (4 motors)
```

## Dependencies

- rclpy
- geometry_msgs
- drone_interfaces
- drone_utils

## Usage

```bash
ros2 launch drone_control control.launch.py
```

## Known Issues

- Position controller uses simple P-control (no feedforward)

## Future Work

- Add feedforward terms
- Add model predictive control
- Add adaptive PID
