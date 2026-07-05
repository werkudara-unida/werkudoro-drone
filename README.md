# Drone From Scratch

Quadcopter simulator built from scratch using ROS 2 Jazzy and Gazebo Harmonic.

## Architecture

```
Mac (VS Code Remote SSH)  →  Arch Linux (Distrobox Ubuntu 24.04)
                                  ├─ ROS 2 Jazzy
                                  ├─ Gazebo Harmonic
                                  └─ drone_ws/ (workspace)
```

## Packages

| Package | Description |
|---------|-------------|
| `drone_interfaces` | Custom ROS 2 messages, services, actions |
| `drone_utils` | Math helpers, transforms |
| `drone_description` | URDF/Xacro drone model |
| `drone_plugins` | C++ Gazebo plugins (motor, physics) |
| `drone_control` | PID controllers, motor mixer |
| `drone_gazebo` | Gazebo worlds, spawn launch |
| `drone_bringup` | System startup |
| `drone_navigation` | Waypoint, mission, obstacle avoidance |
| `drone_vision` | Camera, OpenCV processing |
| `drone_ai` | TFLite inference, detection |

## Quick Start

```bash
# Setup (on Arch with Distrobox)
distrobox create --name drone --image ubuntu:24.04
distrobox enter drone
sudo apt install ros-jazzy-desktop gz-harmonic ros-jazzy-ros-gz
sudo apt install python3-colcon-common-extensions

# Build
cd drone_ws
colcon build
source install/setup.bash

# Run
ros2 launch drone_gazebo sim.launch.py
```

## Tech Stack

- ROS 2 Jazzy
- Gazebo Harmonic
- C++ (Gazebo plugins)
- Python (ROS 2 nodes)
- OpenCV / TensorFlow Lite (AI)

## License

MIT
