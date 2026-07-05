# Quick Start

## Clone & Build

```bash
git clone https://github.com/werkudara-unida/werkudoro-drone.git
cd werkudoro-drone

# Build interfaces first (others depend on it)
colcon build --packages-select drone_interfaces
source install/setup.bash

# Build everything
colcon build
source install/setup.bash
```

## Run Simulation

```bash
# Terminal 1: Start Gazebo + spawn drone
ros2 launch drone_gazebo sim.launch.py

# Terminal 2: Start control stack
ros2 launch drone_control control.launch.py

# Terminal 3: Keyboard control
ros2 run drone_control command_node
```

## Keyboard Controls

| Key | Action |
|-----|--------|
| `w` | Increase altitude |
| `s` | Decrease altitude |
| `a` | Yaw left |
| `d` | Yaw right |
| `i` | Move forward |
| `k` | Move backward |
| `j` | Move left |
| `l` | Move right |
| `q` | Quit |

## Quick Test

```bash
# Check drone is spawned
ros2 topic list

# Check IMU data
ros2 topic echo /imu --once

# Check motor command
ros2 topic echo /motor_command --once
```

## Next Steps

- [Architecture](../architecture.md)
- [PID Tuning Guide](../guides/tuning-pid.md)
