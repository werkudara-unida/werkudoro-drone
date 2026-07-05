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


class CameraNode(Node):
    def __init__(self):
        super().__init__('camera_node')

        self.declare_parameter('process', False)
        self.process = self.get_parameter('process').value

        if HAS_OPENCV:
            self.bridge = CvBridge()
        elif self.process:
            self.get_logger().warn('OpenCV not available, processing disabled')
            self.process = False

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=1
        )

        self.image_sub = self.create_subscription(
            Image, 'camera/image_raw', self.image_callback, qos)
        self.image_pub = self.create_publisher(
            Image, 'camera/image_processed', 10)

        self.get_logger().info('Camera node started')

    def image_callback(self, msg):
        if not self.process:
            self.image_pub.publish(msg)
            return

        try:
            cv_image = self.bridge.imgmsg_to_cv2(msg, 'bgr8')
        except Exception as e:
            self.get_logger().warn(f'Failed to convert image: {e}')
            return

        # Basic processing: resize and convert to grayscale
        processed = cv2.resize(cv_image, (320, 240))

        try:
            img_msg = self.bridge.cv2_to_imgmsg(processed, 'bgr8')
            img_msg.header = msg.header
            self.image_pub.publish(img_msg)
        except Exception as e:
            self.get_logger().warn(f'Failed to publish: {e}')


def main(args=None):
    rclpy.init(args=args)
    node = CameraNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
