# 🤚 MDP - Motion Detection Project

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-Latest-green.svg)](https://opencv.org/)
[![ESP32](https://img.shields.io/badge/Hardware-ESP32-red.svg)](https://www.espressif.com/en/products/socs/esp32)

## 📋 Overview

**MDP** (Motion Detection Project) is a computer vision-based hand detection system that communicates with an ESP32 microcontroller via serial. The system uses webcam input to detect hand presence and sends real-time alerts to the connected hardware.

## 🎯 Features

- 👁️ **Real-Time Detection**: Webcam-based motion/hand detection
- 📡 **Serial Communication**: Direct communication with ESP32 via COM port
- 🎥 **OpenCV Processing**: Brightness-based detection algorithm
- ⚡ **Low Latency**: Immediate response to hand detection

## 🛠️ Hardware Requirements

- **ESP32 Development Board**
- **USB Cable** (for serial communication)
- **Webcam** (built-in or USB)
- **Computer** (Windows/Linux/Mac with Python support)

## 💻 Software Requirements

- Python 3.7 or higher
- OpenCV (cv2)
- PySerial

## 🚀 Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/mdp.git
cd mdp

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install opencv-python pyserial
```

## ⚙️ Configuration

Before running, update the **COM port** in `main.py`:

```python
# CHANGE THIS to your ESP32 COM port
ser = serial.Serial('COM8', 9600, timeout=1)  # Windows: COM3, COM4, etc.
                                               # Linux: /dev/ttyUSB0, /dev/ttyACM0
                                               # Mac: /dev/cu.usbserial-*
```

### Find Your COM Port

**Windows:**
```bash
# In Device Manager → Ports (COM & LPT)
# Or use PowerShell:
Get-WmiObject Win32_SerialPort | Select-Object Name,DeviceID
```

**Linux:**
```bash
ls /dev/ttyUSB* /dev/ttyACM*
# Or
dmesg | grep tty
```

**Mac:**
```bash
ls /dev/cu.*
```

## 🎮 Usage

```bash
# Run the main script
python main.py
```

### How It Works

1. **Camera Initialization**: Opens default webcam (index 0)
2. **Frame Processing**: Captures frames and converts to grayscale
3. **Brightness Analysis**: Calculates average brightness
4. **Detection Logic**: 
   - If `avg_brightness < 120` → Hand detected
   - Sends `"HAND_DETECTED\n"` to ESP32
5. **State Management**: Prevents duplicate messages
6. **Serial Output**: Communicates state changes to ESP32

### Detection Parameters

Adjust sensitivity by changing the brightness threshold:

```python
if avg_brightness < 120:  # Lower value = darker scene needed
    # Hand detected
```

**Tuning Tips:**
- Lower threshold (e.g., 100): Detects only very dark objects
- Higher threshold (e.g., 150): More sensitive, detects lighter objects
- Test in your lighting conditions and adjust accordingly

## 📊 Code Structure

```python
import cv2
import serial
import time

# Initialize serial connection
ser = serial.Serial('COM8', 9600, timeout=1)
time.sleep(2)  # Wait for connection

# Initialize webcam
cap = cv2.VideoCapture(0)

hand_detected = False

while True:
    ret, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    avg_brightness = gray.mean()
    
    # Detection logic with state management
    if avg_brightness < 120:
        if not hand_detected:
            ser.write(b"HAND_DETECTED\n")
            hand_detected = True
    else:
        if hand_detected:
            ser.write(b"NO_HAND\n")
            hand_detected = False
    
    # Display frame (optional)
    cv2.imshow('MDP - Hand Detection', frame)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
```

## 🔧 ESP32 Arduino Code

Example Arduino code to receive detection events:

```cpp
void setup() {
  Serial.begin(9600);
  pinMode(LED_BUILTIN, OUTPUT);
}

void loop() {
  if (Serial.available()) {
    String command = Serial.readStringUntil('\n');
    
    if (command == "HAND_DETECTED") {
      digitalWrite(LED_BUILTIN, HIGH);
      Serial.println("Hand detected - LED ON");
    }
    else if (command == "NO_HAND") {
      digitalWrite(LED_BUILTIN, LOW);
      Serial.println("No hand - LED OFF");
    }
  }
}
```

## 🚀 Enhancements

### Planned Features
- [ ] Advanced hand tracking (MediaPipe/OpenPose)
- [ ] Gesture recognition
- [ ] Multiple hand detection
- [ ] Wireless communication (WiFi/Bluetooth)
- [ ] Data logging and analytics
- [ ] GUI configuration panel

### Alternative Detection Methods

**1. Contour-Based Detection:**
```python
# Find contours in thresholded image
contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
```

**2. Background Subtraction:**
```python
backSub = cv2.createBackgroundSubtractorMOG2()
fgMask = backSub.apply(frame)
```

**3. MediaPipe Hands:**
```python
import mediapipe as mp
mp_hands = mp.solutions.hands
hands = mp_hands.Hands()
```

## 🧪 Troubleshooting

### Common Issues

**1. "Cannot open COM port"**
- Check if ESP32 is connected
- Verify correct COM port in code
- Close other programs using the port (Arduino IDE, PuTTY)

**2. "Camera not found"**
- Change camera index: `cv2.VideoCapture(1)` or `cv2.VideoCapture(2)`
- Check camera permissions

**3. "No module named 'cv2'"**
```bash
pip install opencv-python
```

**4. "No module named 'serial'"**
```bash
pip install pyserial
```

**5. False detections**
- Adjust brightness threshold
- Improve lighting conditions
- Consider background subtraction

## 📈 Applications

- 🤖 **Robot Control**: Hand gesture-based robot control
- 🏠 **Home Automation**: Touchless switch activation
- 🎮 **Gaming**: Motion-controlled games
- 🚗 **Automotive**: Driver attention monitoring
- 🏭 **Industrial**: Safety zone monitoring

## 📝 License

MIT License - See LICENSE file

## 📞 Support

For issues or questions:
- GitHub Issues: [Open an issue](https://github.com/yourusername/mdp/issues)
- Email: mdp.project@example.com

---

**Simple motion detection with powerful applications** 🤚📹
