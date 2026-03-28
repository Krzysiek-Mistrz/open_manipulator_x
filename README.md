# Open Manipulator X - 6-DOF Robotic Arm

A versatile 6-degree-of-freedom (6-DOF) robotic arm designed for educational and research applications. This project features a robust mechanical structure powered by high-torque servos and a specialized Pololu Maestro controller.

## Key Features
- **6-DOF Movement:** Full range of motion for complex manipulation tasks (Waist, Shoulder, Elbow, Wrist Pitch, Wrist Roll, and Gripper).
- **High-Torque Actuation:** Driven by MG996R metal-gear servos for reliable lifting and holding capacity.
- **Precise Control:** Integrated with the Pololu USC02A Micro Maestro controller for smooth and accurate servo movements.
- **Programmable Sequences:** Support for scripted motion paths and real-time serial control.
- **Custom Hardware:** Tailored PCB and mechanical mounts for enhanced durability.

## Project Status: Completed ✅
- [x] Mechanical assembly and structure stabilization.
- [x] High-torque servo integration (MG996R).
- [x] Pololu Micro Maestro configuration and wiring.
- [x] Movement range calibration for all 6 joints.
- [x] Implementation of basic pick-and-place operation sequences.
- [x] Integrated control interface over serial communication.

## Project Structure & Dependencies
```text
open_manipulator_x/
├── scripts/                # Python scripts for serial control
│   ├── maestro_gateway.py  # Gateway class for the Maestro protocol
│   └── arm_demo.py         # Pick and place demonstration script
├── media/                  # Photos of the physical robotic arm
│   ├── manip_zdj_1.jpg     # Front view of the arm
│   ├── manip_zdj_2.jpg     # Close-up of the gripper
│   └── manip_zdj_3.jpg     # Side view/assembly detail
├── README.md               # Main project documentation
└── LICENSE                 # Project license
```

## Hardware & Software
- **Microcontroller:** Pololu USC02A (Micro Maestro).
- **Actuators:** 6x MG996R High-Torque Servos.
- **Power Supply:** 6V High-Current DC Adapter.
- **Software:** Pololu Maestro Control Center, Custom Serial Communication Scripts.

## Build & Operation Instructions

### 1. Hardware Assembly
Assemble the mechanical arm structure using the CAD designs provided in the external repository. Ensure all MG996R servos are correctly seated and the gripper mechanism moves freely.

### 2. Controller Configuration
1. Connect the Pololu Micro Maestro to your PC via USB.
2. Use the **Pololu Maestro Control Center** to set the pulse width limits (min/max) for each joint to prevent mechanical stall.
3. Configure the startup positions for all 6 servos to ensure a safe home position.

### 3. Running Scripts
You can control the arm using the provided Python scripts.
1. **Install dependencies:** `pip install pyserial`
2. **Run the demo:**
   ```bash
   cd scripts
   python3 arm_demo.py
   ```
*Note: Ensure the serial port (`/dev/ttyACM0` by default) matches your system configuration.*

## Architecture
The arm operates on a distributed control architecture. The Pololu Micro Maestro manages high-level PWM generation and speed/acceleration ramping for each servo, while an external computer or microcontroller can send high-level motion commands over a standard serial interface.

## Multimedia

### Physical Robotic Arm
![Manipulator Front](media/manip_zdj_1.jpg)
![Manipulator Gripper](media/manip_zdj_2.jpg)
![Manipulator Side](media/manip_zdj_3.jpg)

## CAD & PCB Designs
All mechanical parts (CAD) and electronic circuits (PCB) are available in the dedicated repository:
[electronics_robotics_designs](https://github.com/Krzysiek-Mistrz/electronics_robotics_designs.git)

---
Developed by Krzychu @ 2026.
