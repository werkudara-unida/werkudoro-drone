import rclpy
from rclpy.node import Node

from geometry_msgs.msg import TwistStamped, PoseStamped
from std_srvs.srv import Trigger
from drone_interfaces.srv import SetMode, SetAltitude
from drone_interfaces.msg import DroneState

import math
import sys
import tty
import termios


class CommandNode(Node):
    def __init__(self):
        super().__init__('command_node')

        self.mode = 0  # 0=MANUAL
        self.target_altitude = 0.0
        self.target_x = 0.0
        self.target_y = 0.0
        self.target_yaw = 0.0
        self.step_alt = 0.5
        self.step_pos = 0.5
        self.step_yaw = 0.1

        self.attitude_pub = self.create_publisher(
            TwistStamped, 'attitude_command', 10)
        self.target_pub = self.create_publisher(
            PoseStamped, 'target_position', 10)

        self.mode_srv = self.create_service(SetMode, 'set_mode', self.set_mode_cb)
        self.alt_srv = self.create_service(SetAltitude, 'set_altitude', self.set_alt_cb)

        self.get_logger().info('Command node started')
        self.get_logger().info('Controls: w/s=altitude, a/d=yaw, i/k=forward/back, j/l=left/right, q=quit')

    def set_mode_cb(self, request, response):
        self.mode = request.mode
        response.success = True
        response.message = f'Mode set to {self.mode}'
        self.get_logger().info(f'Mode changed to {self.mode}')
        return response

    def set_alt_cb(self, request, response):
        self.target_altitude = request.altitude
        self.publish_target()
        response.success = True
        response.message = f'Target altitude: {self.target_altitude}m'
        return response

    def publish_target(self):
        msg = PoseStamped()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.header.frame_id = 'map'
        msg.position.x = self.target_x
        msg.position.y = self.target_y
        msg.position.z = self.target_altitude
        msg.orientation.w = 1.0
        self.target_pub.publish(msg)

    def process_key(self, key):
        if key == 'q':
            return False
        elif key == 'w':
            self.target_altitude += self.step_alt
        elif key == 's':
            self.target_altitude = max(0.0, self.target_altitude - self.step_alt)
        elif key == 'a':
            self.target_yaw += self.step_yaw
        elif key == 'd':
            self.target_yaw -= self.step_yaw
        elif key == 'i':
            self.target_x += self.step_pos
        elif key == 'k':
            self.target_x -= self.step_pos
        elif key == 'j':
            self.target_y += self.step_pos
        elif key == 'l':
            self.target_y -= self.step_pos

        self.get_logger().info(
            f'Target: x={self.target_x:.1f} y={self.target_y:.1f} '
            f'z={self.target_altitude:.1f} yaw={self.target_yaw:.1f}'
        )
        self.publish_target()
        return True


def main(args=None):
    rclpy.init(args=args)
    node = CommandNode()

    fd = sys.stdin.fileno()
    old_settings = termios.tcgetattr(fd)

    try:
        tty.setraw(fd)
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
            if sys.stdin.readable():
                ch = sys.stdin.read(1)
                if ch:
                    if not node.process_key(ch):
                        break
    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
