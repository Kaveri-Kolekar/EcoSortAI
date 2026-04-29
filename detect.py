detect.py
from ultralytics import YOLO
import cv2

class WasteDetector:
    def __init__(self, model_path):
        self.model = YOLO("model/best.pt")

    def detect_waste(self, image_path):
        img = cv2.imread(image_path)
        results = self.model(img)

        best_label = None
        best_conf = 0

        for r in results:
            for box in r.boxes:
                label = model.names[int(box.cls)]
        
                if label in ["bottle", "cup", "book"]:
                    print("Dry Waste")
        
                elif label in ["banana", "apple"]:
                    print("Wet Waste")
        
                elif label in ["laptop", "cell phone", "keyboard"]:
                    print("E-Waste")

        for r in results:
            for box in r.boxes:
                cls_id = int(box.cls[0])
                label = self.model.names[cls_id]
                conf = float(box.conf[0])

                print("Detected:", label, "Confidence:", conf)

                if conf > best_conf:
                    best_conf = conf
                    best_label = label

        if best_conf > 0.3:
            return best_label

        return None