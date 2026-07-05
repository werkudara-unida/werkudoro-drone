# drone_vision

Camera processing and OpenCV-based vision.

## Nodes

### camera_node

Subscribes to camera image, optionally processes it.

| Topic | Type | Direction |
|-------|------|-----------|
| `/camera/image_raw` | Image | Subscribe |
| `/camera/image_processed` | Image | Publish |

**Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `process` | false | Enable image processing |

## Dependencies

- OpenCV (`opencv-python`)
- cv_bridge

## Usage

```bash
# Start camera node with processing
ros2 run drone_vision camera_node --ros-args -p process:=true
```
