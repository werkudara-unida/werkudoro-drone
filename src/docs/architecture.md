# Architecture

## System Overview

```
┌─────────────────────────────────────────────────────┐
│                    Gazebo Harmonic                    │
│  ┌──────────┐  ┌──────────┐  ┌──────────────────┐  │
│  │ Physics   │  │ Sensors  │  │ Motor Plugin     │  │
│  │ Engine    │  │ (IMU,    │  │ (RPM → Thrust)   │  │
│  │ (DART)   │  │  GPS,    │  │                  │  │
│  │          │  │  Camera, │  │                  │  │
│  │          │  │  LiDAR)  │  │                  │  │
│  └────┬─────┘  └────┬─────┘  └────────┬─────────┘  │
│       │              │                 │             │
└───────┼──────────────┼─────────────────┼─────────────┘
        │              │                 │
   ┌────▼──────────────▼─────────────────▼────┐
   │              ROS 2 Topics                 │
   │  /imu  /gps  /camera  /lidar  /motor_cmd │
   └────┬──────────────┬─────────────────┬────┘
        │              │                 │
┌───────▼──────────────▼─────────────────▼─────────────┐
│                  ROS 2 Nodes                          │
│                                                       │
│  ┌─────────────┐  ┌──────────────┐  ┌─────────────┐ │
│  │ Control     │  │ Navigation   │  │ Vision/AI   │ │
│  │             │  │              │  │             │ │
│  │ - Alt PID   │  │ - Waypoint   │  │ - Camera    │ │
│  │ - Att PID   │  │ - Mission    │  │ - Detector  │ │
│  │ - Pos PID   │  │ - Obstacle   │  │ - Tracker   │ │
│  │ - Mixer     │  │              │  │             │ │
│  └─────────────┘  └──────────────┘  └─────────────┘ │
│                                                       │
└───────────────────────────────────────────────────────┘
```

## Data Flow

### Sensor Data
```
Gazebo Sensor → gz-bridge → /sensor_msgs → Drone State Publisher → /drone_state
```

### Control Loop
```
/target_position → Position Controller → /attitude_command
                                            ↓
                            Attitude Controller → /motor_command
                                                    ↓
                                    Motor Plugin → Gazebo Physics
```

### Motor Mixing
```
(total_thrust, roll, pitch, yaw) → Mixer → [FL, FR, RR, RL] RPM
                                                  ↓
                                        Motor Plugin → Force + Torque
```

## Coordinate Frames

- **map** — world fixed frame (NED or ENU)
- **base_link** — drone body frame
- **imu_link** — IMU sensor frame
- **gps_link** — GPS sensor frame
- **camera_link** — camera frame
- **lidar_link** — LiDAR frame

## Package Dependencies

```
drone_interfaces ← (all packages)
drone_utils ← drone_control, drone_navigation
drone_description ← drone_gazebo, drone_bringup
drone_plugins ← drone_gazebo
drone_control ← drone_bringup
drone_gazebo ← drone_bringup
drone_navigation ← (standalone)
drone_vision ← (standalone)
drone_ai ← (standalone)
```

## Physics Model

### Thrust
```
F_thrust = k_t × ω²
where ω = RPM × 2π/60
```

### Torque (reaction)
```
τ_reaction = k_q × ω² × direction
```

### Aerodynamic Drag
```
F_drag = -k_d × |v| × v
```

### Angular Drag
```
τ_drag = -k_d_angular × ω
```

## Parameters

All parameters are configurable via YAML files in each package's `config/` directory.
See [Parameters Guide](../guides/tuning-pid.md) for details.
