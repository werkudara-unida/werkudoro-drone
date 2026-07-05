from drone_utils.math_utils import clamp


class MotorMixer:
    def __init__(self, mass=1.5, arm_length=0.25, thrust_coeff=1.5e-5):
        self.mass = mass
        self.arm_length = arm_length
        self.thrust_coeff = thrust_coeff
        self.gravity = 9.81

        # Motor directions: 1=CW, -1=CCW
        # Layout: FL=0, FR=1, RR=2, RL=3
        self.motor_directions = [1, -1, 1, -1]

        # Arm distances from center (X config, 45 degrees)
        d = arm_length * 0.7071
        self.motor_positions = [
            (d, -d),    # FL
            (d, d),     # FR
            (-d, d),    # RR
            (-d, -d),   # RL
        ]

    def mix(self, total_thrust, roll_torque, pitch_torque, yaw_torque):
        """
        Convert desired forces/torques to per-motor thrusts.

        Args:
            total_thrust: Total upward thrust (N)
            roll_torque: Desired roll torque (N*m)
            pitch_torque: Desired pitch torque (N*m)
            yaw_torque: Desired yaw torque (N*m)

        Returns:
            List of 4 motor thrusts (N)
        """
        # Mix matrix for X configuration
        # Each motor contributes to thrust, roll, pitch, yaw
        d = self.arm_length * 0.7071
        half_thrust = total_thrust / 4.0

        motor_thrusts = [0.0] * 4

        for i in range(4):
            x, y = self.motor_positions[i]
            direction = self.motor_directions[i]

            # Thrust contribution
            motor_thrusts[i] = half_thrust

            # Roll: motors at +y produce positive roll
            motor_thrusts[i] += roll_torque * y / (2.0 * d * d)

            # Pitch: motors at +x produce positive pitch
            motor_thrusts[i] += pitch_torque * x / (2.0 * d * d)

            # Yaw: direction determines yaw contribution
            motor_thrusts[i] += yaw_torque * direction / (4.0 * d)

        # Clamp to non-negative
        motor_thrusts = [max(0.0, t) for t in motor_thrusts]

        return motor_thrusts

    def thrust_to_rpm(self, thrust):
        """Convert thrust (N) to RPM."""
        if thrust <= 0:
            return 0.0
        omega_sq = thrust / self.thrust_coeff
        omega = omega_sq ** 0.5
        return omega * 60.0 / (2.0 * 3.14159)

    def thrusts_to_rpms(self, thrusts):
        """Convert list of thrusts to RPMs."""
        return [self.thrust_to_rpm(t) for t in thrusts]

    def compute_hover_thrust(self):
        """Compute RPM needed to hover (thrust = weight)."""
        weight = self.mass * self.gravity
        return self.thrust_to_rpm(weight / 4.0)
