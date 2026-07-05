import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from geometry_msgs.msg import TwistStamped
from drone_interfaces.msg import DroneState, MotorCommand
from drone_control.pid import PIDController
from drone_control.mixer import MotorMixer
from drone_utils.transforms import euler_from_quaternion


class AttitudeController(Node):
    def __init__(self):
        super().__init__('attitude_controller')

        self.declare_parameter('roll_kp', 3.0)
        self.declare_parameter('roll_ki', 0.1)
        self.declare_parameter('roll_kd', 1.0)
        self.declare_parameter('pitch_kp', 3.0)
        self.declare_parameter('pitch_ki', 0.1)
        self.declare_parameter('pitch_kd', 1.0)
        self.declare_parameter('yaw_kp', 2.0)
        self.declare_parameter('yaw_ki', 0.0)
        self.declare_parameter('yaw_kd', 0.5)
        self.declare_parameter('mass', 1.5)

        self.roll_pid = PIDController(
            kp=self.get_parameter('roll_kp').value,
            ki=self.get_parameter('roll_ki').value,
            kd=self.get_parameter('roll_kd').value,
            output_min=-5.0, output_max=5.0
        )
        self.pitch_pid = PIDController(
            kp=self.get_parameter('pitch_kp').value,
            ki=self.get_parameter('pitch_ki').value,
            kd=self.get_parameter('pitch_kd').value,
            output_min=-5.0, output_max=5.0
        )
        self.yaw_pid = PIDController(
            kp=self.get_parameter('yaw_kp').value,
            ki=self.get_parameter('yaw_ki').value,
            kd=self.get_parameter('yaw_kd').value,
            output_min=-2.0, output_max=2.0
        )

        self.mixer = MotorMixer(mass=self.get_parameter('mass').value)
        self.target_roll = 0.0
        self.target_pitch = 0.0
        self.target_yaw = 0.0
        self.target_thrust = self.mixer.compute_hover_thrust() * 4.0
        self.armed = False

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.state_sub = self.create_subscription(
            DroneState, 'drone_state', self.state_callback, qos)
        self.cmd_sub = self.create_subscription(
            TwistStamped, 'attitude_command', self.command_callback, 10)
        self.motor_pub = self.create_publisher(
            MotorCommand, 'motor_command', 10)

        self.get_logger().info('Attitude controller started')

    def state_callback(self, msg):
        self.armed = msg.armed
        if not self.armed:
            return

        # Current orientation
        roll, pitch, yaw = euler_from_quaternion(msg.pose.orientation)

        # PID for each axis
        roll_torque = self.roll_pid.compute(self.target_roll - roll)
        pitch_torque = self.pitch_pid.compute(self.target_pitch - pitch)
        yaw_torque = self.yaw_pid.compute(self.target_yaw - yaw)

        # Mix to motor thrusts
        thrusts = self.mixer.mix(
            self.target_thrust, roll_torque, pitch_torque, yaw_torque
        )
        rpms = self.mixer.thrusts_to_rpms(thrusts)

        cmd = MotorCommand()
        cmd.motor0_rpm = rpms[0]
        cmd.motor1_rpm = rpms[1]
        cmd.motor2_rpm = rpms[2]
        cmd.motor3_rpm = rpms[3]
        self.motor_pub.publish(cmd)

    def command_callback(self, msg):
        self.target_roll = msg.angular.x
        self.target_pitch = msg.angular.y
        self.target_yaw = msg.angular.z
        self.target_thrust = msg.linear.z if msg.linear.z > 0 else self.target_thrust


def main(args=None):
    rclpy.init(args=args)
    node = AttitudeController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
