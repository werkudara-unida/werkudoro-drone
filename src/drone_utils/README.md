# drone_utils

Math utilities and transform helpers.

## Architecture

```
transforms.py → Quaternion/Euler conversion
math_utils.py → Math helpers (clamp, lerp, rotation matrices)
```

## Dependencies

- geometry_msgs
- numpy

## Usage

```python
from drone_utils.transforms import quaternion_from_euler
from drone_utils.math_utils import clamp
```

## Known Issues

- None

## Future Work

- Add SLERP interpolation
- Add Kalman filter utilities
- Add geodetic coordinate conversions
