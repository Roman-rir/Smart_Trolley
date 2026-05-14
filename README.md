# Smart Grocery Shopping Trolley

**Project:** Smart Grocery Shopping Trolley with Product Scanning, Weight Verification, and Human-Following Capability

**Course:** INTELLIGENT ROBOTICS AND AUTOMATION (SPRING 24-25)

**Section:** A

**Submission Date:** 03-06-25

**Group:** 7

## Team Members

| Name | ID |
|------|-----|
| MST. MAKSUDA AKTER SRABONI | 22-47578-2 |
| KAUSHIK RAY | 22-46616-1 |
| MD. ROBIUL ISLAM ROMAN | 22-46490-1 |

## Project Overview

A smart trolley that detects products automatically by measuring weight and verifying by scanning barcodes, displaying the total price. The trolley also follows the user with obstacle detection.

## Problems Solved

- Shoppers lose track of total expenditure during shopping
- Long waiting times at checkout counters
- Human errors during scanning and billing
- Accessibility challenges for elderly or physically impaired shoppers

## Benefits

- Real-time display of total cost for budget management
- Improved checkout efficiency
- Enhanced billing accuracy
- Human-following capability for reduced physical burden

## Hardware Components

1. Raspberry Pi 3 Model B (4GB)
2. Load Cell + HX711 Amplifier
3. Raspberry Pi Camera Module V2 (8MP)
4. Ultrasonic Sensors (HC-SR04)
5. LCD Display (8x2)
6. DC Motors x2
7. L298N Motor Driver
8. Breadboard
9. Buck Converter
10. Wire

## Software Components

### 1. Human Following Robot (`src/human_following_robot.py`)
- QR code detection and tracking
- Obstacle detection using ultrasonic sensors
- Manual/Auto mode control via web interface
- Real-time video streaming

### 2. Weight Measurement (`src/weight_qr_display.py`)
- Weight measurement using HX711 load cell amplifier
- QR code generation based on measured weight
- Display on ST7735 TFT screen

### 3. QR Code Scanning Web App (`src/qr_scan_web.py`)
- Real-time QR code scanning from IP camera
- Logging scanned data to CSV
- Web interface for viewing scan history

## Installation

```bash
pip install -r requirements.txt
```

## Usage

1. **Human Following Mode:**
   ```bash
   python src/human_following_robot.py
   ```

2. **Weight Measurement:**
   ```bash
   python src/weight_qr_display.py
   ```

3. **QR Code Scanning Web App:**
   ```bash
   python src/qr_scan_web.py
   ```

## Project Documentation

See `docs/Project report Robotics(1).pdf` for complete technical documentation.

## References

[1] Sudipta Ranjan Subudhi, Ponnalagu R. N., "An Intelligent Shopping Cart with Automatic Product Detection and Secure Payment System," IEEE INDICON, 2019.

[2] Shivika Srivastava et al., "IoT-based Human-Guided Smart Shopping Cart System for Shopping," Saudi Journal of Engineering and Technology, 2020.

[3] K. G. Sawarkar, Sanchit Pandey, "Smart Shopping Cart for Physically Challenged," IJERT, 2022.