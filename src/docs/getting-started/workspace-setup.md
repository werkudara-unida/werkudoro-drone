# Workspace Setup

## Directory Structure

```
drone_ws/
├── src/
│   ├── drone_interfaces/    # Custom messages, services, actions
│   ├── drone_utils/         # Math helpers
│   ├── drone_description/   # URDF model
│   ├── drone_plugins/       # C++ Gazebo plugins
│   ├── drone_control/       # PID controllers, mixer
│   ├── drone_gazebo/        # Worlds, spawn launch
│   ├── drone_bringup/       # System startup
│   ├── drone_navigation/    # Waypoint, mission
│   ├── drone_vision/        # Camera, OpenCV
│   ├── drone_ai/            # TFLite inference
│   └── docs/                # Documentation
├── build/
├── install/
└── log/
```

## Build Order

```bash
# 1. Interfaces first (others depend on it)
colcon build --packages-select drone_interfaces
source install/setup.bash

# 2. Utils (control and navigation depend on it)
colcon build --packages-select drone_utils
source install/setup.bash

# 3. Everything else
colcon build
source install/setup.bash
```

## Useful Aliases

Add to `~/.bashrc`:
```bash
alias dd='cd ~/drone_ws'
alias bs='colcon build && source install/setup.bash'
alias br='ros2 launch drone_gazebo sim.launch.py'
alias bc='ros2 launch drone_control control.launch.py'
```

## Environment Variables

```bash
# Set ROS domain ID (for multiple ROS2 instances)
export ROS_DOMAIN_ID=0

# Use sim time (for Gazebo)
export GZ_SIM_SYSTEM_ID=drone

# Verbosity
export RCUTILS_LOGGING_SEVERITY_THRESHOLD=INFO
```
