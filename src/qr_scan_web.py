import cv2
import csv
import time
import threading
from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

# IP Camera stream (replace this with your phone's URL)
ip_camera_url = 'http://192.168.159.126:8080/video'
cap = cv2.VideoCapture(ip_camera_url)
detector = cv2.QRCodeDetector()

# Global storage
scan_log = []
last_scanned_data = ""
last_scan_time = 0


# Background thread for scanning QR codes
def scan_qr():
    global last_scanned_data, last_scan_time, scan_log
    while True:
        ret, img = cap.read()
        if not ret:
            continue

        data, bbox, _ = detector.detectAndDecode(img)
        if bbox is not None and data:
            now = datetime.now()
            timestamp = now.strftime("%d-%b-%Y %H:%M:%S")

            if data != last_scanned_data or (time.time() - last_scan_time) > 5:
                print("Scanned:", data, timestamp)

                # Log to memory and file
                scan_log.append((data, timestamp))
                with open('Database.csv', mode='a', newline='') as csvfile:
                    csv_writer = csv.writer(csvfile, delimiter=',', quotechar='"', quoting=csv.QUOTE_ALL)
                    csv_writer.writerow([data, timestamp])

                last_scanned_data = data
                last_scan_time = time.time()


# Web route to display logs
@app.route('/')
def index():
    return render_template('index.html', data=scan_log[::-1])  # show latest first


# Start scanning thread before Flask app
if __name__ == '__main__':
    thread = threading.Thread(target=scan_qr, daemon=True)
    thread.start()
    app.run(host='0.0.0.0', port=5000, debug=False)