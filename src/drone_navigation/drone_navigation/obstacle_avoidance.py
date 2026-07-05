import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import TwistStamped
from drone_interfaces.msg import DroneState

import math


class ObstacleAvoidance(Node):
    def __init__(self):
        super().__init__('obstacle_avoidance')

        self.declare_parameter('safe_distance', 2.0)
        self.declare_parameter('avoidance_speed', 1.0)
        self.declare_parameter('enabled', True)

        self.safe_distance = self.get_parameter('safe_distance').value
        self.avoidance_speed = self.get_parameter('avoidance_speed').value
        self.enabled = self.get_parameter('enabled').value

        self.latest_scan = None

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.scan_sub = self.create_subscription(
            LaserScan, 'lidar', self.scan_callback, qos)
        self.cmd_sub = self.create_subscription(
            TwistStamped, 'attitude_command', self.cmd_callback, 10)
        self.cmd_pub = self.create_publisher(
            TwistStamped, 'attitude_command', 10)

        self.get_logger().info('Obstacle avoidance started')

    def scan_callback(self, msg):
        self.latest_scan = msg

    def cmd_callback(self, msg):
        if not self.enabled or self.latest_scan is None:
            self.cmd_pub.publish(msg)
            return

        scan = self.latest_scan
        min_dist = float('inf')
        min_angle = 0.0

        for i, r in enumerate(scan.ranges):
            if scan.range_min < r < scan.range_max:
                angle = scan.angle_min + i * scan.angle_increment
                if r < min_dist:
                    min_dist = r
                    min_angle = angle

        if min_dist < self.safe_distance:
            # Object detected, steer away
            avoidance_cmd = TwistStamped()
            avoidance_cmd.header.stamp = self.get_clock().now().now_to_msg()
            avoidance_cmd.header.frame_id = 'base_link'

            # Steer perpendicular to obstacle direction
            steer_angle = min_angle + math.pi / 2.0
            avoidance_cmd.linear.x = -self.avoidance_speed * math.cos(steer_angle)
            avoidance_cmd.linear.y = -self.avoidance_speed * math.sin(steer_angle)
            avoidance_cmd.linear.z = msg.linear.z
            avoidance_cmd.angular = msg.angular

            self.get_logger().warn(
                f'Obstacle at {min_dist:.1f}m, avoiding!'
            )
            self.cmd_pub.publish(avoidance_cmd)
        else:
            self.cmd_pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleAvoidance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
