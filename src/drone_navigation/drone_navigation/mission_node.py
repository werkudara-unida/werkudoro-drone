import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from geometry_msgs.msg import PoseStamped
from drone_interfaces.msg import DroneState, Mission, Waypoint
from drone_interfaces.action import ExecuteMission

from rclpy.action import ActionServer
import math
import yaml
import os


class MissionExecutor(Node):
    def __init__(self):
        super().__init__('mission_node')

        self.current_pos = None
        self.current_waypoint_idx = 0
        self.mission_active = False
        self.mission = None

        self.acceptance_radius = 0.5

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.state_sub = self.create_subscription(
            DroneState, 'drone_state', self.state_callback, qos)
        self.target_pub = self.create_publisher(
            PoseStamped, 'target_position', 10)

        self.action_server = ActionServer(
            self, ExecuteMission, 'execute_mission',
            self.execute_mission_callback)

        self.get_logger().info('Mission executor started')

    def state_callback(self, msg):
        self.current_pos = msg.pose.position
        if self.mission_active:
            self.check_waypoint()

    def execute_mission_callback(self, goal_handle):
        self.mission = goal_handle.request.mission
        self.current_waypoint_idx = 0
        self.mission_active = True

        self.get_logger().info(
            f'Mission started: {self.mission.mission_name} '
            f'({len(self.mission.waypoints)} waypoints)'
        )

        # Send first waypoint
        self.send_waypoint()

        # Wait for completion
        while self.mission_active and rclpy.ok():
            import time
            time.sleep(0.1)

        goal_handle.succeed()
        result = ExecuteMission.Result()
        result.success = True
        result.message = 'Mission completed'
        return result

    def send_waypoint(self):
        if self.current_waypoint_idx >= len(self.mission.waypoints):
            self.get_logger().info('All waypoints reached!')
            self.mission_active = False
            return

        wp = self.mission.waypoints[self.current_waypoint_idx]
        target = PoseStamped()
        target.header.stamp = self.get_clock().now().to_msg()
        target.header.frame_id = 'map'
        target.position.x = wp.latitude
        target.position.y = wp.longitude
        target.position.z = wp.altitude
        target.orientation.w = 1.0
        self.target_pub.publish(target)

        self.get_logger().info(
            f'Heading to waypoint {self.current_waypoint_idx + 1}/'
            f'{len(self.mission.waypoints)}'
        )

    def check_waypoint(self):
        if self.current_pos is None or self.mission is None:
            return

        wp = self.mission.waypoints[self.current_waypoint_idx]
        dx = wp.latitude - self.current_pos.x
        dy = wp.longitude - self.current_pos.y
        dz = wp.altitude - self.current_pos.z
        distance = math.sqrt(dx*dx + dy*dy + dz*dz)

        if distance < self.acceptance_radius:
            self.get_logger().info(
                f'Waypoint {self.current_waypoint_idx + 1} reached!'
            )
            self.current_waypoint_idx += 1
            self.send_waypoint()


def main(args=None):
    rclpy.init(args=args)
    node = MissionExecutor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
