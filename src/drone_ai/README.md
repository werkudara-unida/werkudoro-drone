# drone_ai

AI inference with TensorFlow Lite.

## Architecture

```
detector_node → Subscribe /camera/image_raw → TFLite inference → Publish /camera/detections
```

## Dependencies

- rclpy
- sensor_msgs
- opencv-python
- cv-bridge
- numpy
- tflite-runtime (optional)

## Usage

```bash
ros2 launch drone_ai ai.launch.py
```

## Known Issues

- No model included (user must provide)

## Future Work

- Add YOLO model
- Add object tracking
- Add landing target detection
- Add person detection
