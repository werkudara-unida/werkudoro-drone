# Drone From Scratch

Quadcopter simulator built from scratch using ROS 2 Jazzy and Gazebo Harmonic.

## Quick Start

```bash
# Clone
git clone https://github.com/werkudara-unida/werkudoro-drone.git
cd werkudoro-drone

# Build
colcon build --packages-select drone_interfaces
source install/setup.bash
colcon build

# Run
ros2 launch drone_gazebo sim.launch.py
```

## Documentation

| Section | Description |
|---------|-------------|
| [Architecture](docs/architecture.md) | System design and data flow |
| [Roadmap](docs/roadmap.md) | Development phases and timeline |
| [Getting Started](docs/getting-started/) | Installation, setup, quick start |
| [Packages](docs/packages/) | Per-package documentation |
| [Guides](docs/guides/) | How-to guides |
| [API Reference](docs/api/) | Messages, services, actions |
| [Development](docs/development/) | Contributing, standards, testing |

## Tech Stack

- **ROS 2 Jazzy** — middleware
- **Gazebo Harmonic** — physics simulation
- **C++** — Gazebo plugins (motor, physics)
- **Python** — ROS 2 nodes (control, navigation, AI)
- **OpenCV** — computer vision
- **TensorFlow Lite** — AI inference

## License

MIT
