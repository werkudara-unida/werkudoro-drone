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
