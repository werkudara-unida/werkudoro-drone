# Coding Standards

## Python

- Follow PEP 8
- Type hints for function signatures
- Docstrings for public functions
- Max line length: 100

```python
def compute_thrust(rpm: float, coeff: float = 1.5e-5) -> float:
    """Compute thrust from RPM.

    Args:
        rpm: Motor RPM
        coeff: Thrust coefficient

    Returns:
        Thrust in Newtons
    """
    omega = rpm * 0.10472  # 2*pi/60
    return coeff * omega * omega
```

## C++

- Follow ROS 2 style guide
- Use `snake_case` for variables/functions
- Use `PascalCase` for classes
- Use `kConstant` for constants

## Xacro/URDF

- Use macros for repeated components
- Parameterize dimensions
- Add Gazebo material tags

## YAML

- 2-space indentation
- Descriptive parameter names
- Include units in comments

## Files

- One class per file (Python)
- One plugin per file (C++)
- Descriptive filenames

## Naming

| Item | Convention | Example |
|------|-----------|---------|
| Package | `snake_case` | `drone_control` |
| Node | `snake_case` | `altitude_controller` |
| Topic | `snake_case` | `/motor_command` |
| File | `snake_case` | `altitude_controller.py` |
| Class | `PascalCase` | `PIDController` |
| Function | `snake_case` | `compute_thrust` |
| Variable | `snake_case` | `motor_rpm` |
| Constant | `kPascalCase` | `kThrustCoeff` |
