# drone_vision

Camera processing and OpenCV-based vision.

## Architecture

```
camera_node → Subscribe /camera/image_raw → Process → Publish /camera/image_processed
```

## Dependencies

- rclpy
- sensor_msgs
- opencv-python
- cv-bridge

## Usage

```bash
ros2 launch drone_vision vision.launch.py
```

## Known Issues

- Processing disabled by default

## Future Work

- Add ArUco marker detection
- Add optical flow
- Add visual odometry
