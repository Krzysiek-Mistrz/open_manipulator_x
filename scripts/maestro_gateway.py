import serial
import time

class MaestroGateway:
    """
    Gateway for controlling the Pololu Micro Maestro servo controller.
    Supports basic commands like Set Target, Set Speed, and Set Acceleration.
    """

    def __init__(self, port='/dev/ttyACM0', baud=9600):
        self.ser = serial.Serial(port, baud)

    def set_target(self, channel, target):
        """
        Sets the target position of a servo on the specified channel.
        Target values are in units of 0.25us (e.g., 6000 = 1500us).
        """
        lsb = target & 0x7F
        msb = (target >> 7) & 0x7F
        cmd = bytes([0x84, channel, lsb, msb])
        self.ser.write(cmd)

    def set_speed(self, channel, speed):
        """
        Sets the speed limit for a servo on the specified channel.
        Speed is in units of 0.25us / 10ms.
        """
        lsb = speed & 0x7F
        msb = (speed >> 7) & 0x7F
        cmd = bytes([0x87, channel, lsb, msb])
        self.ser.write(cmd)

    def set_acceleration(self, channel, accel):
        """
        Sets the acceleration limit for a servo on the specified channel.
        Acceleration is in units of (0.25us / 10ms) / 80ms.
        """
        lsb = accel & 0x7F
        msb = (accel >> 7) & 0x7F
        cmd = bytes([0x89, channel, lsb, msb])
        self.ser.write(cmd)

    def close(self):
        self.ser.close()

if __name__ == '__main__':
    maestro = MaestroGateway()
    print("Moving servo 0 to center...")
    maestro.set_speed(0, 10)
    maestro.set_acceleration(0, 5)
    maestro.set_target(0, 6000)
    time.sleep(1)
    maestro.close()
