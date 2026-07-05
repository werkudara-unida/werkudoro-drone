# Testing

## Unit Tests

### Python

```bash
# Run all tests
python -m pytest src/drone_utils/test/

# Run specific test
python -m pytest src/drone_utils/test/test_math_utils.py -v
```

### C++

```bash
# Build with tests
colcon build --cmake-args -DBUILD_TESTING=ON

# Run tests
colcon test
colcon test-result --verbose
```

## Integration Tests

### Launch Test

```bash
# Test drone spawns without error
ros2 launch drone_gazebo sim.launch.py &
sleep 5
ros2 topic list | grep imu
```

### Control Test

```bash
# Test PID controller responds
ros2 topic pub /target_pose geometry_msgs/PoseStamped \
    "{header: {frame_id: 'map'}, position: {z: 2.0}}" \
    --once
```

## Manual Testing Checklist

- [ ] Drone spawns in Gazebo
- [ ] IMU topic publishes data
- [ ] GPS topic publishes data
- [ ] Camera topic publishes images
- [ ] Motor command topic accepts commands
- [ ] Drone responds to motor commands
- [ ] Altitude controller maintains height
- [ ] Attitude controller stabilizes
- [ ] Position controller moves drone
- [ ] Waypoint follower reaches waypoints
- [ ] Mission executor completes missions
- [ ] Obstacle avoidance reacts to obstacles
