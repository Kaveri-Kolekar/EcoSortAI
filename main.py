main.py
from control.devices import init_devices, rotate_and_capture
from inference.detect import WasteDetector
import time
import sys

WASTE_ANGLES = {
    "dry": 0,
    "wet": 90,
    "ewaste": 170
}

def main():
    init_devices()
    detector = WasteDetector("model/best.pt")

    print("System ready...")

    last_detected = None

    while True:
        print("Capturing image...")
        image_path = rotate_and_capture(90)

        if image_path is None:
            continue

        waste_type = detector.detect_waste(image_path)

        if waste_type in WASTE_ANGLES:
            angle = WASTE_ANGLES[waste_type]
            print(f"{waste_type.upper()} detected → rotating bin")
            rotate_and_capture(angle)
        else:
            print("No new valid waste detected")

        time.sleep(3)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("System stopped safely")