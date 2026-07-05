import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from sensor_msgs.msg import Image
from std_msgs.msg import Header

try:
    import cv2
    from cv_bridge import CvBridge
    HAS_OPENCV = True
except ImportError:
    HAS_OPENCV = False

try:
    import numpy as np
    HAS_NUMPY = True
except ImportError:
    HAS_NUMPY = False

import os
import yaml


class DetectorNode(Node):
    def __init__(self):
        super().__init__('detector_node')

        self.declare_parameter('model_path', '')
        self.declare_parameter('confidence_threshold', 0.5)
        self.declare_parameter('labels_file', '')

        self.model_path = self.get_parameter('model_path').value
        self.confidence_threshold = self.get_parameter('confidence_threshold').value

        self.interpreter = None
        self.labels = []

        if self.model_path and os.path.exists(self.model_path):
            self.load_model()
        else:
            self.get_logger().warn(f'Model not found: {self.model_path}')

        if HAS_OPENCV:
            self.bridge = CvBridge()

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=1
        )

        self.image_sub = self.create_subscription(
            Image, 'camera/image_raw', self.image_callback, qos)
        self.detection_pub = self.create_publisher(
            Image, 'camera/detections', 10)

        self.get_logger().info('Detector node started')

    def load_model(self):
        try:
            from tflite_runtime.interpreter import Interpreter
            self.interpreter = Interpreter(model_path=self.model_path)
            self.interpreter.allocate_tensors()
            self.get_logger().info(f'Model loaded: {self.model_path}')

            # Load labels
            labels_file = self.get_parameter('labels_file').value
            if labels_file and os.path.exists(labels_file):
                with open(labels_file, 'r') as f:
                    self.labels = [line.strip() for line in f.readlines()]
        except ImportError:
            self.get_logger().warn('tflite_runtime not available')
        except Exception as e:
            self.get_logger().error(f'Failed to load model: {e}')

    def image_callback(self, msg):
        if not HAS_OPENCV or not self.interpreter:
            return

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception:
            return

        # Run inference
        input_details = self.interpreter.get_input_details()
        output_details = self.interpreter.get_output_details()

        # Preprocess
        input_shape = input_details[0]['shape']
        h, w = input_shape[1], input_shape[2]
        resized = cv2.resize(cv_image, (w, h))
        input_data = np.expand_dims(resized, axis=0).astype(np.uint8)

        self.interpreter.set_tensor(input_details[0]['index'], input_data)
        self.interpreter.invoke()

        # Get results
        boxes = self.interpreter.get_tensor(output_details[0]['index'])[0]
        classes = self.interpreter.get_tensor(output_details[1]['index'])[0]
        scores = self.interpreter.get_tensor(output_details[2]['index'])[0]

        # Draw detections
        h_img, w_img = cv_image.shape[:2]
        for i in range(len(scores)):
            if scores[i] > self.confidence_threshold:
                y1, x1, y2, x2 = boxes[i]
                x1, y1 = int(x1 * w_img), int(y1 * h_img)
                x2, y2 = int(x2 * w_img), int(y2 * h_img)

                label = self.labels[int(classes[i])] if self.labels else str(int(classes[i]))
                conf = scores[i]

                cv2.rectangle(cv_image, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(cv_image, f'{label}: {conf:.2f}',
                           (x1, y1 - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

        try:
            img_msg = self.bridge.cv2_to_imgmsg(cv_image, 'bgr8')
            img_msg.header = msg.header
            self.detection_pub.publish(img_msg)
        except Exception:
            pass


def main(args=None):
    rclpy.init(args=args)
    node = DetectorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
