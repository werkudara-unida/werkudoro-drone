import math
import numpy as np


def clamp(value, min_val, max_val):
    """Clamp value between min and max."""
    return max(min_val, min(max_val, value))


def lerp(a, b, t):
    """Linear interpolation between a and b."""
    return a + (b - a) * t


def deadband(value, band):
    """Apply deadband. Returns 0 if |value| < band."""
    if abs(value) < band:
        return 0.0
    return value


def low_pass_filter(current, new, alpha):
    """Simple low-pass filter. alpha in [0, 1], smaller = smoother."""
    return alpha * new + (1.0 - alpha) * current


def rotation_matrix_body_to_world(roll, pitch, yaw):
    """Rotation matrix from body frame to world (NED) frame."""
    cr = math.cos(roll)
    sr = math.sin(roll)
    cp = math.cos(pitch)
    sp = math.sin(pitch)
    cy = math.cos(yaw)
    sy = math.sin(yaw)

    R = np.array([
        [cp * cy, sr * sp * cy - cr * sy, cr * sp * cy + sr * sy],
        [cp * sy, sr * sp * sy + cr * cy, cr * sp * sy - sr * cy],
        [-sp, sr * cp, cr * cp]
    ])
    return R


def body_rates_to_world(omega_body, roll, pitch, yaw):
    """Convert body angular velocity to world frame angular velocity."""
    R = rotation_matrix_body_to_world(roll, pitch, yaw)
    return R @ np.array(omega_body)
