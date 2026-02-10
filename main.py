import cv2
import serial
import time

# CHANGE THIS to your ESP32 COM port
ser = serial.Serial('COM8', 9600, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(0)

hand_detected = False

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Convert to grayscale
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Simple brightness-based detection (demo logic)
    avg_brightness = gray.mean()

    if avg_brightness < 120:
        if not hand_detected:
            ser.write(b"HAND_DETECTED\n")
            hand_detected = True
    else:
        if hand_detected:
            ser.write(b"NO_HAND\n")
            hand_detected = False

    cv2.putText(frame,
                "Hand Detected" if hand_detected else "No Hand",
                (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2)

    cv2.imshow("Laptop Camera", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
ser.close()
