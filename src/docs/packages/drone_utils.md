# drone_utils

Math utilities and transform helpers.

## Modules

### transforms.py

| Function | Description |
|----------|-------------|
| `quaternion_from_euler(roll, pitch, yaw)` | Euler → Quaternion |
| `euler_from_quaternion(q)` | Quaternion → (roll, pitch, yaw) |
| `quaternion_multiply(q1, q2)` | Quaternion multiplication |
| `normalize_angle(angle)` | Normalize to [-π, π] |

### math_utils.py

| Function | Description |
|----------|-------------|
| `clamp(value, min, max)` | Clamp value |
| `lerp(a, b, t)` | Linear interpolation |
| `deadband(value, band)` | Apply deadband |
| `low_pass_filter(current, new, alpha)` | Simple LPF |
| `rotation_matrix_body_to_world(roll, pitch, yaw)` | Body → World rotation matrix |
| `body_rates_to_world(omega, roll, pitch, yaw)` | Body angular velocity → World |

## Usage

```python
from drone_utils.transforms import quaternion_from_euler, euler_from_quaternion
from drone_utils.math_utils import clamp, lerp
```
