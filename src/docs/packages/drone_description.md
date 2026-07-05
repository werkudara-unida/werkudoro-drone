# drone_description

URDF/Xacro drone model with sensors.

## Files

```
urdf/
├── drone.urdf.xacro           # Main model
└── components/
    ├── frame.urdf.xacro       # Body (base_link)
    ├── arm.urdf.xacro         # 4x arm
    ├── motor.urdf.xacro       # 4x motor mount
    ├── propeller.urdf.xacro   # 4x propeller
    ├── imu.urdf.xacro         # IMU sensor
    ├── gps.urdf.xacro         # GPS sensor
    ├── camera.urdf.xacro      # RGB camera
    └── lidar.urdf.xacro       # LiDAR
config/
└── drone_params.yaml          # Physical parameters
```

## Drone Specs

| Parameter | Value |
|-----------|-------|
| Total mass | 1.5 kg |
| Arm length | 0.25 m |
| Body size | 0.15 × 0.15 × 0.05 m |
| Propeller radius | 0.12 m |
| Max RPM | 12000 |
| Thrust coefficient | 1.5e-5 |

## Motor Layout

```
    FL (0) ---- FR (1)
     |              |
     |    BODY      |
     |              |
    RL (3) ---- RR (2)
```

- FL, RR: CW
- FR, RL: CCW

## Parameters

All physical parameters are in `config/drone_params.yaml`.

## Visualization

```bash
# View in RViz2
ros2 launch robot_state_publisher robot_state_publisher.launch.py \
    robot_description:=$(xacro $(ros2 pkg prefix drone_description)/urdf/drone.urdf.xacro)
```
