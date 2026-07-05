import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from sensor_msgs.msg import Imu, NavSatFix
from geometry_msgs.msg import Pose, Twist, Vector3
from drone_interfaces.msg import DroneState

import math


class DroneStatePublisher(Node):
    def __init__(self):
        super().__init__('drone_state_publisher')

        self.declare_parameter('frame_id', 'base_link')
        self.frame_id = self.get_parameter('frame_id').value

        self.imu_data = None
        self.gps_data = None
        self.battery_voltage = 12.6
        self.battery_percentage = 100.0

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.imu_sub = self.create_subscription(
            Imu, 'imu', self.imu_callback, qos)
        self.gps_sub = self.create_subscription(
            NavSatFix, 'gps', self.gps_callback, qos)

        self.state_pub = self.create_publisher(
            DroneState, 'drone_state', 10)

        self.timer = self.create_timer(0.02, self.publish_state)  # 50Hz

        self.get_logger().info('Drone state publisher started')

    def imu_callback(self, msg):
        self.imu_data = msg

    def gps_callback(self, msg):
        self.gps_data = msg

    def publish_state(self):
        state = DroneState()
        state.header.stamp = self.get_clock().now().to_msg()
        state.header.frame_id = self.frame_id

        if self.imu_data:
            state.pose.orientation = self.imu_data.orientation
            state.velocity.angular = self.imu_data.angular_velocity

            # Estimate velocity from IMU (simple integration)
            accel = self.imu_data.linear_acceleration
            state.velocity.linear.x = accel.x * 0.02
            state.velocity.linear.y = accel.y * 0.02
            state.velocity.linear.z = accel.z * 0.02

        if self.gps_data:
            state.latitude = self.gps_data.latitude
            state.longitude = self.gps_data.longitude
            state.gps_altitude = self.gps_data.altitude

        state.battery_voltage = self.battery_voltage
        state.battery_percentage = self.battery_percentage

        # TODO: read from parameter or topic
        state.mode = 0
        state.armed = False

        self.state_pub.publish(state)


def main(args=None):
    rclpy.init(args=args)
    node = DroneStatePublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
