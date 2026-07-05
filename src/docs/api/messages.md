# Messages Reference

## MotorCommand

```msg
# Motor RPM commands for 4 motors
# Motor layout: front-left=0, front-right=1, rear-right=2, rear-left=3

float64 motor0_rpm
float64 motor1_rpm
float64 motor2_rpm
float64 motor3_rpm
```

## DroneState

```msg
# Complete drone state

# Pose
geometry_msgs/Pose pose
geometry_msgs/Twist velocity

# Angular velocity (body frame)
geometry_msgs/Vector3 angular_velocity

# Motor state
float64[4] motor_rpm

# Sensors
float64 altitude_barometer
float64 latitude
float64 longitude
float64 gps_altitude
float64 battery_voltage
float64 battery_percentage

# Status
uint8 mode  # 0=MANUAL, 1=ALTITUDE_HOLD, 2=POSITION, 3=MISSION
bool armed
```

## Waypoint

```msg
# Waypoint definition

# Position
float64 latitude
float64 longitude
float64 altitude

# Orientation
float64 yaw

# Timing
float64 hold_time    # seconds to hold at this waypoint
float64 acceptance_radius  # meters, how close is "close enough"

# Actions
uint8 action  # 0=NONE, 1=TAKE_PHOTO, 2=HOVER, 3=LAND
```

## Mission

```msg
# Mission definition

string mission_id
string mission_name
drone_interfaces/Waypoint[] waypoints
```
