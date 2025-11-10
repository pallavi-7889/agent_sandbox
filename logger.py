
# logger.py
import csv
import random
from pathlib import Path

class CSVLogger:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['timestamp','state','action','reward','confidence','episode','step'])

    def log(self, timestamp, state, action, reward, episode, step):
        confidence = round(random.uniform(0.4, 1.0), 3)
        with open(self.path, 'a', newline='') as f:
            w = csv.writer(f)
            w.writerow([timestamp, state, action, reward, confidence, episode, step])

class CommLogger:
    def __init__(self, path):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.path, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['time','sender','receiver','msg_type','payload'])

    def log_comm(self, time_iso, sender, receiver, msg_type, payload_json):
        with open(self.path, 'a', newline='') as f:
            w = csv.writer(f)
            w.writerow([time_iso, sender, receiver, msg_type, payload_json])

    def log_comm_fallback(self, time_iso, sender, receiver, msg_type, payload_str):
        with open(self.path, 'a', newline='') as f:
            w = csv.writer(f)
            w.writerow([time_iso, sender, receiver, msg_type, payload_str])
