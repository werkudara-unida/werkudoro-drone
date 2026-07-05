# drone_plugins

C++ Gazebo plugins for motor control and physics.

## Plugins

### MotorPlugin

Converts RPM commands to thrust and torque forces.

**Input:** `/motor_command` (MotorCommand msg)
**Output:** Force + torque applied to drone link

**Physics:**
```
thrust = k_t × ω²
torque = k_q × ω² × direction
ω = RPM × 2π/60
```

**Parameters (SDF):**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `thrust_coeff` | 1.5e-5 | Thrust coefficient |
| `torque_coeff` | 2.0e-7 | Torque coefficient |
| `arm_length` | 0.25 | Motor arm length |

### PhysicsPlugin

Applies aerodynamic effects.

**Features:**
- Linear drag: `F = -k × |v| × v`
- Angular drag: `τ = -k × ω`
- Ground effect (optional)

**Parameters (SDF):**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `drag_linear` | 0.1 | Linear drag coefficient |
| `drag_angular` | 0.01 | Angular drag coefficient |
| `ground_effect` | true | Enable ground effect |
| `ground_effect_h0` | 0.3 | Ground effect reference height |

## Build

```bash
colcon build --packages-select drone_plugins
```

## Dependencies

- gz-sim8
- gz-transport8
- gz-common5
- gz-math7
- rclcpp
- drone_interfaces
