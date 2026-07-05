# Services Reference

## SetMode

Switch flight mode.

```srv
# Request
uint8 mode  # 0=MANUAL, 1=ALTITUDE_HOLD, 2=POSITION, 3=MISSION

# Response
bool success
string message
```

**Example:**
```bash
ros2 service call /set_mode drone_interfaces/srv/SetMode "{mode: 1}"
```

## SetAltitude

Set target altitude.

```srv
# Request
float64 altitude  # meters above ground

# Response
bool success
string message
```

**Example:**
```bash
ros2 service call /set_altitude drone_interfaces/srv/SetAltitude "{altitude: 3.0}"
```
