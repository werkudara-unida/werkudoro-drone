# drone_ai

AI inference with TensorFlow Lite.

## Nodes

### detector_node

Runs TFLite model for object detection.

| Topic | Type | Direction |
|-------|------|-----------|
| `/camera/image_raw` | Image | Subscribe |
| `/camera/detections` | Image | Publish |

**Parameters:**
| Parameter | Default | Description |
|-----------|---------|-------------|
| `model_path` | `""` | Path to .tflite model |
| `confidence_threshold` | 0.5 | Minimum confidence |
| `labels_file` | `""` | Path to labels file |

## Setup

1. Download a TFLite model (e.g., COCO MobileNet)
2. Place in `models/` directory
3. Set `model_path` parameter

## Usage

```bash
ros2 run drone_ai detector_node --ros-args \
    -p model_path:=/path/to/model.tflite \
    -p confidence_threshold:=0.5
```
