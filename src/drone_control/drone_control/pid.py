import time
from drone_utils.math_utils import clamp


class PIDController:
    def __init__(self, kp=0.0, ki=0.0, kd=0.0, output_min=-1.0, output_max=1.0):
        self.kp = kp
        self.ki = ki
        self.kd = kd
        self.output_min = output_min
        self.output_max = output_max

        self._integral = 0.0
        self._prev_error = 0.0
        self._prev_time = None

    def reset(self):
        self._integral = 0.0
        self._prev_error = 0.0
        self._prev_time = None

    def compute(self, error, dt=None):
        if dt is None:
            now = time.time()
            if self._prev_time is None:
                self._prev_time = now
            dt = now - self._prev_time
            self._prev_time = now

        if dt <= 0:
            return 0.0

        # Proportional
        p = self.kp * error

        # Integral with anti-windup
        self._integral += error * dt
        i = self.ki * self._integral

        # Derivative
        derivative = (error - self._prev_error) / dt
        d = self.kd * derivative

        self._prev_error = error

        # Sum and clamp
        output = p + i + d
        return clamp(output, self.output_min, self.output_max)

    def set_gains(self, kp=None, ki=None, kd=None):
        if kp is not None:
            self.kp = kp
        if ki is not None:
            self.ki = ki
        if kd is not None:
            self.kd = kd
