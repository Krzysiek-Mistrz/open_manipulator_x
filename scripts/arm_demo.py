from maestro_gateway import MaestroGateway
import time

WAIST = 0
SHOULDER = 1
ELBOW = 2
WRIST_PITCH = 3
WRIST_ROLL = 4
GRIPPER = 5

HOME_POS = [6000, 6000, 6000, 6000, 6000, 6000]

def move_to_pos(gateway, pos_list, speed=20, accel=10):
    """Move all servos to target positions simultaneously."""
    for i, target in enumerate(pos_list):
        gateway.set_speed(i, speed)
        gateway.set_acceleration(i, accel)
        gateway.set_target(i, target)

def main():
    try:
        gateway = MaestroGateway(port='/dev/ttyACM0')
        print("Connected to Micro Maestro. Starting demo...")

        print("Moving to Home position...")
        move_to_pos(gateway, HOME_POS)
        time.sleep(2)

        print("Picking sequence...")
        gateway.set_target(GRIPPER, 4000)
        time.sleep(1)
        gateway.set_target(SHOULDER, 5000)
        gateway.set_target(ELBOW, 7000)
        time.sleep(1.5)
        gateway.set_target(GRIPPER, 7000)
        time.sleep(1)

        print("Lifting and rotating...")
        gateway.set_target(SHOULDER, 6000)
        gateway.set_target(ELBOW, 6000)
        time.sleep(1)
        gateway.set_target(WAIST, 8000)
        time.sleep(2)

        print("Placing sequence...")
        gateway.set_target(SHOULDER, 5000)
        gateway.set_target(ELBOW, 7000)
        time.sleep(1)
        gateway.set_target(GRIPPER, 4000)
        time.sleep(1)

        print("Demo complete. Returning home...")
        move_to_pos(gateway, HOME_POS)
        time.sleep(2)

    except Exception as e:
        print(f"Error: {e}")
    finally:
        gateway.close()

if __name__ == "__main__":
    main()
