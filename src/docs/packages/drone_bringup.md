# drone_bringup

System startup and launch configurations.

## Launch Files

### bringup.launch.py

Full system launch. Includes:
1. Gazebo simulation
2. Control stack

**Usage:**
```bash
ros2 launch drone_bringup bringup.launch.py
```

**Arguments:**
| Argument | Default | Description |
|----------|---------|-------------|
| `world` | `empty.sdf` | Gazebo world |

### sensors.launch.py

Sensor nodes only (robot_state_publisher + joint_state_publisher).

## Parameters

Master config: `config/params.yaml`

Contains all tunable parameters for the entire system.
