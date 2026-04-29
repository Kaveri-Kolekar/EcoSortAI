logger
import csv
import os
from datetime import datetime

LOG_FILE = "detections.csv"

def save_detection(waste_type):
    file_exists = os.path.isfile(LOG_FILE)

    with open(LOG_FILE, mode="a", newline="") as file:
        writer = csv.writer(file)

        # Write header only once
        if not file_exists:
            writer.writerow(["timestamp", "waste_type"])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            waste_type
        ])