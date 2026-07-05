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
