# PID Tuning Guide

## Overview

The drone uses 3 levels of PID control:

```
Position (XYZ) → Attitude (Roll/Pitch/Yaw) → Motor RPM
```

## Tuning Order

1. **Attitude first** (inner loop)
2. **Altitude second**
3. **Position last** (outer loop)

## Attitude PID

### Roll/Pitch

Start with:
```
kp: 3.0
ki: 0.1
kd: 1.0
```

**Tuning steps:**
1. Set ki=0, kd=0
2. Increase kp until drone oscillates
3. Set kp to 60% of oscillation value
4. Increase kd to reduce oscillation
5. Small ki to eliminate steady-state error

### Yaw

Start with:
```
kp: 2.0
ki: 0.0
kd: 0.5
```

Yaw is easier to tune. Less critical than roll/pitch.

## Altitude PID

Start with:
```
kp: 2.0
ki: 0.5
kd: 0.8
```

**Key:** Gravity compensation is added separately. PID only handles the error.

## Position PID

Start with:
```
x_kp: 1.0
x_ki: 0.05
x_kd: 0.3
```

Position controller converts velocity to tilt angle. Max tilt is limited to 0.5 rad (~30°).

## Common Issues

| Symptom | Fix |
|---------|-----|
| Oscillation | Reduce kp, increase kd |
| Drift | Increase ki |
| Slow response | Increase kp |
| Overshoot | Increase kd, reduce kp |
| Unstable | Start from low gains, increase gradually |

## Online Resources

- [PID Tuning Guide (PX4)](https://docs.px4.io/main/en/config_fw/pid_tuning.html)
- [Attitude Control (ArduPilot)](https://ardupilot.org/copter/docs/ac_rollpitch_tuning.html)
