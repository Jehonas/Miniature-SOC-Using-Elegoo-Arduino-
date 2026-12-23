# Miniature-SOC-Using-Elegoo-Arduino-
# Mini SOC Hub

## Project Overview

A miniature Security Operations Center (SOC) dashboard built using an ELEGOO UNO R3, Python, and C++.

The project is designed to monitor and display system information, including:

- Network traffic monitoring.
- CPU utilization.
- RAM usage.
- Detection of attempted logins to the device.
- Real-time security monitoring displayed on an LCD screen.

## Hardware Requirements

- ELEGOO UNO R3 Arduino board.
- LCD display.
- Potentiometer.
- USB cable.
- Breadboard and jumper wires.
- Computer running Windows.

## Software Requirements

- Arduino IDE.
- Python 3.
- Required Python libraries (see installation instructions below).

## Installation & Setup

### Step 1 — Assemble the Hardware

Build the physical SOC Hub using the ELEGOO UNO R3, LCD display, potentiometer, and required wiring.

### Step 2 — Upload the Arduino Code

1. Connect the ELEGOO UNO R3 to your computer using USB.
2. Open Arduino IDE.
3. Open the `SOC_Hub.ino` file located in the `Arduino` folder.
4. Select the correct board (Arduino Uno).
5. Select the correct COM port.
6. Click Upload.

If successful, the LCD should display:

`SOC MONITOR Starting...`

### Step 3 — Install Python Requirements

Install Python 3 if it is not already installed.

Open a terminal in the project directory and install the required dependencies:

```bash
pip install -r requirements.txt
```

### Step 4 — Run the Python Monitoring Script

Navigate to the Python folder and execute:

```bash
python soc_monitor.py
```

The Python application collects system and security information and communicates with the Arduino over USB serial.

### Step 5 — Enjoy Your Mini SOC Dashboard!

Once communication is established, your LCD will display the monitoring information provided by the Python application.

## How It Works

The project uses two components:

**Arduino (C++):**
- Controls the LCD display.
- Receives monitoring information over serial communication.
- Displays incoming information.

**Computer (Python):**
- Collects CPU and RAM utilization.
- Monitors network activity.
- Checks relevant system security events for login attempts.
- Sends monitoring information to the Arduino.

## Project Goals

This project was created to gain practical experience with:
- Python programming.
- C++ and embedded systems.
- Serial communication.
- System monitoring.
- Network security.
- Security event monitoring.
