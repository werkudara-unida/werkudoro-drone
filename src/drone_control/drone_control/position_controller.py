import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from geometry_msgs.msg import PoseStamped, TwistStamped
from drone_interfaces.msg import DroneState
from drone_control.pid import PIDController
from drone_control.mixer import MotorMixer
from drone_utils.transforms import euler_from_quaternion

import math


class PositionController(Node):
    def __init__(self):
        super().__init__('position_controller')

        # Position PIDs (world frame)
        self.x_pid = PIDController(kp=1.0, ki=0.05, kd=0.3,
                                   output_min=-2.0, output_max=2.0)
        self.y_pid = PIDController(kp=1.0, ki=0.05, kd=0.3,
                                   output_min=-2.0, output_max=2.0)
        self.z_pid = PIDController(kp=2.0, ki=0.5, kd=0.8,
                                   output_min=0.0, output_max=20.0)

        # Attitude limits
        self.max_tilt = 0.5  # radians (~30 deg)

        self.target_x = 0.0
        self.target_y = 0.0
        self.target_z = 0.0
        self.target_yaw = 0.0
        self.armed = False
        self.mixer = MotorMixer()

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.state_sub = self.create_subscription(
            DroneState, 'drone_state', self.state_callback, qos)
        self.target_sub = self.create_subscription(
            PoseStamped, 'target_position', self.target_callback, 10)
        self.attitude_pub = self.create_publisher(
            TwistStamped, 'attitude_command', 10)

        self.get_logger().info('Position controller started')

    def state_callback(self, msg):
        self.armed = msg.armed
        if not self.armed:
            return

        # Current position
        x = msg.pose.position.x
        y = msg.pose.position.y
        z = msg.pose.position.z

        # Velocity feedforward (for damping)
        vx = msg.velocity.linear.x
        vy = msg.velocity.linear.y
        vz = msg.velocity.linear.z

        # Position to desired velocity
        vel_x = self.x_pid.compute(self.target_x - x)
        vel_y = self.y_pid.compute(self.target_y - y)

        # Velocity to tilt angle (small angle approximation)
        roll = math.atan2(vel_y, 9.81)
        pitch = math.atan2(-vel_x, 9.81)

        # Clamp tilt
        roll = max(-self.max_tilt, min(self.max_tilt, roll))
        pitch = max(-self.max_tilt, min(self.max_tilt, pitch))

        # Altitude
        alt_thrust = self.z_pid.compute(self.target_z - z)
        alt_thrust += self.mixer.mass * 9.81  # gravity compensation

        # Publish attitude command
        cmd = TwistStamped()
        cmd.header.stamp = self.get_clock().now().to_msg()
        cmd.angular.x = roll
        cmd.angular.y = pitch
        cmd.angular.z = self.target_yaw
        cmd.linear.z = alt_thrust
        self.attitude_pub.publish(cmd)

    def target_callback(self, msg):
        self.target_x = msg.position.x
        self.target_y = msg.position.y
        self.target_z = msg.position.z
        _, _, self.target_yaw = euler_from_quaternion(msg.orientation)


def main(args=None):
    rclpy.init(args=args)
    node = PositionController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
