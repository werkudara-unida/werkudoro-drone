import rclpy
from rclpy.node import Node
from rclpy.qos import QoSProfile, ReliabilityPolicy, DurabilityPolicy

from geometry_msgs.msg import PoseStamped, TwistStamped
from drone_interfaces.msg import DroneState, MotorCommand
from drone_control.pid import PIDController
from drone_control.mixer import MotorMixer


class AltitudeController(Node):
    def __init__(self):
        super().__init__('altitude_controller')

        self.declare_parameter('kp', 2.0)
        self.declare_parameter('ki', 0.5)
        self.declare_parameter('kd', 0.8)
        self.declare_parameter('mass', 1.5)

        kp = self.get_parameter('kp').value
        ki = self.get_parameter('ki').value
        kd = self.get_parameter('kd').value
        mass = self.get_parameter('mass').value

        self.pid = PIDController(
            kp=kp, ki=ki, kd=kd,
            output_min=0.0, output_max=20.0
        )
        self.mixer = MotorMixer(mass=mass)
        self.target_altitude = 0.0
        self.current_altitude = 0.0
        self.armed = False

        qos = QoSProfile(
            reliability=ReliabilityPolicy.BEST_EFFORT,
            durability=DurabilityPolicy.VOLATILE,
            depth=10
        )

        self.state_sub = self.create_subscription(
            DroneState, 'drone_state', self.state_callback, qos)
        self.target_sub = self.create_subscription(
            PoseStamped, 'target_pose', self.target_callback, 10)
        self.motor_pub = self.create_publisher(
            MotorCommand, 'motor_command', 10)

        self.get_logger().info('Altitude controller started')

    def state_callback(self, msg):
        self.current_altitude = msg.pose.position.z
        self.armed = msg.armed

        if not self.armed:
            return

        error = self.target_altitude - self.current_altitude
        total_thrust = self.pid.compute(error)

        # Add gravity compensation
        total_thrust += self.mixer.mass * 9.81

        # Equal thrust to all motors (altitude only)
        rpms = self.mixer.thrusts_to_rpms(
            [total_thrust / 4.0] * 4
        )

        cmd = MotorCommand()
        cmd.motor0_rpm = rpms[0]
        cmd.motor1_rpm = rpms[1]
        cmd.motor2_rpm = rpms[2]
        cmd.motor3_rpm = rpms[3]
        self.motor_pub.publish(cmd)

    def target_callback(self, msg):
        self.target_altitude = msg.position.z


def main(args=None):
    rclpy.init(args=args)
    node = AltitudeController()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
