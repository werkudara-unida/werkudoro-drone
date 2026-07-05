import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from geometry_msgs.msg import PoseStamped
from drone_interfaces.msg import DroneState, Waypoint
from drone_utils.math_utils import clamp

import math


class WaypointFollower(Node):
    def __init__(self):
        super().__init__('waypoint_node')

        self.declare_parameter('acceptance_radius', 0.5)
        self.declare_parameter('max_speed', 2.0)

        self.acceptance_radius = self.get_parameter('acceptance_radius').value
        self.max_speed = self.get_parameter('max_speed').value

        self.current_pos = None
        self.target_waypoint = None
        self.waypoint_active = False

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.state_sub = self.create_subscription(
            DroneState, 'drone_state', self.state_callback, qos)
        self.waypoint_sub = self.create_subscription(
            Waypoint, 'waypoint', self.waypoint_callback, 10)
        self.target_pub = self.create_publisher(
            PoseStamped, 'target_position', 10)

        self.get_logger().info('Waypoint follower started')

    def state_callback(self, msg):
        self.current_pos = msg.pose.position
        if self.waypoint_active and self.target_waypoint is not None:
            self.follow_waypoint()

    def waypoint_callback(self, msg):
        self.target_waypoint = msg
        self.waypoint_active = True
        self.get_logger().info(
            f'New waypoint: x={msg.latitude:.4f} y={msg.longitude:.4f} z={msg.altitude:.1f}'
        )

    def follow_waypoint(self):
        if self.current_pos is None or self.target_waypoint is None:
            return

        dx = self.target_waypoint.latitude - self.current_pos.x
        dy = self.target_waypoint.longitude - self.current_pos.y
        dz = self.target_waypoint.altitude - self.current_pos.z
        distance = math.sqrt(dx*dx + dy*dy + dz*dz)

        if distance < self.acceptance_radius:
            self.get_logger().info('Waypoint reached!')
            self.waypoint_active = False
            return

        # Normalize and scale to max speed
        speed = min(self.max_speed, distance)
        vx = dx / distance * speed
        vy = dy / distance * speed
        vz = dz / distance * speed

        # Simple P controller for position
        target = PoseStamped()
        target.header.stamp = self.get_clock().now().to_msg()
        target.header.frame_id = 'map'
        target.position.x = self.current_pos.x + vx * 0.1
        target.position.y = self.current_pos.y + vy * 0.1
        target.position.z = self.current_pos.z + vz * 0.1
        target.orientation.w = 1.0
        self.target_pub.publish(target)


def main(args=None):
    rclpy.init(args=args)
    node = WaypointFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
