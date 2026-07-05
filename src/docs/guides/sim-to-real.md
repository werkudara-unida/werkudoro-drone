# Sim-to-Real Guide

## Overview

This project is designed for eventual transfer to real hardware.

## Key Differences: Sim vs Real

| Aspect | Simulation | Real Hardware |
|--------|-----------|---------------|
| Physics | Perfect (within model) | Imperfect, wind, vibration |
| Sensors | No noise (unless added) | Noisy, delayed |
| Motors | Instant response | ESC delay, battery voltage drop |
| GPS | Perfect | 2-3m accuracy |
| Communication | Zero latency | WiFi/RC latency |

## Preparing for Sim-to-Real

### 1. Add Sensor Noise

In URDF, add noise to sensors:
```xml
<noise>
  <mean>0</mean>
  <stddev>0.5</stddev>
</noise>
```

### 2. Add Motor Delay

In motor plugin, add simple delay model:
```cpp
// Simple first-order delay
actual_rpm = alpha * commanded_rpm + (1-alpha) * prev_rpm;
// alpha = 0.1 for ~100ms response time
```

### 3. Tune Conservatively

- Lower PID gains than simulation
- Add larger safety margins
- Test in wind simulation first

### 4. Test Incrementally

1. Hover only (manual mode)
2. Altitude hold
3. Position hold
4. Waypoint following
5. Full mission

## Hardware Requirements

| Component | Recommended |
|-----------|-------------|
| Flight Controller | Pixhawk 6X or similar |
| Motors | 2212 or 2216 KV920 |
| ESCs | 20A BLHeli_S |
| Battery | 3S 2200mAh LiPo |
| Frame | F450 or similar |
| GPS | M8N or M10 |
| RC | FrSky or similar |

## Resources

- [PX4 Sim-to-Real Guide](https://docs.px4.io/main/en/dev_test/dev_testing.html)
- [ArduPilot Simulation](https://ardupilot.org/copter/docs/simulation.html)
