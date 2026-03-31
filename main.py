import cv2
import numpy as np
from plyer import notification
import time
import os

# Initialize Haar Cascades for Face detection
# These are built-in to OpenCV
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def main():
    cap = cv2.VideoCapture(0)
    
    # Calibration variables
    calibrated = False
    ref_y = 0
    ref_h = 0
    
    bad_posture_start_time = 0
    alert_triggered = False
    ALERT_DELAY = 5 # seconds
    
    print("PostureGuru (Haar Version): Running...")
    print("TIP: Sit up straight and press 'c' to Calibrate your good posture.")

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
            
        frame = cv2.flip(frame, 1)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, 1.3, 5)
        
        status = "Waiting for Calibration..."
        color = (255, 255, 255) # White
        
        if len(faces) > 0:
            # We take the largest face detected (closest to camera)
            (x, y, w, h) = sorted(faces, key=lambda f: f[2]*f[3], reverse=True)[0]
            
            # Draw face rectangle
            cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
            
            if calibrated:
                # Posture Logic:
                # 1. Slouching: y (head top) moves down significantly
                # 2. Leaning too close: h (height) increases significantly
                y_diff = y - ref_y
                h_diff = h - ref_h
                
                # Thresholds (tunable)
                SLOUCH_THRESHOLD = 30 # pixels
                LEAN_THRESHOLD = 40 # pixels
                
                if y_diff > SLOUCH_THRESHOLD:
                    status = "Slouching Detected!"
                    color = (0, 0, 255) # Red
                elif h_diff > LEAN_THRESHOLD:
                    status = "Leaning Too Close!"
                    color = (0, 0, 200) # Dark Red
                else:
                    status = "Good Posture"
                    color = (0, 255, 0) # Green
                
                # Notification logic
                if status != "Good Posture":
                    if bad_posture_start_time == 0:
                        bad_posture_start_time = time.time()
                    else:
                        elapsed = time.time() - bad_posture_start_time
                        if elapsed > ALERT_DELAY and not alert_triggered:
                            notification.notify(
                                title="PostureGuru Alert",
                                message=f"Please adjust your position! {status}",
                                app_name="PostureGuru",
                                timeout=5
                            )
                            alert_triggered = True
                else:
                    bad_posture_start_time = 0
                    alert_triggered = False
            else:
                status = "Press 'c' to Calibrate"
                color = (0, 255, 255) # Yellow
            
            # Calibration action
            if cv2.waitKey(1) & 0xFF == ord('c'):
                ref_y = y
                ref_h = h
                calibrated = True
                print(f"Calibrated! Ref Y: {ref_y}, Ref H: {ref_h}")
                
        else:
            status = "No face detected"
            color = (0, 165, 255) # Orange
            
        # Display instructions and status
        cv2.putText(frame, f"Status: {status}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2, cv2.LINE_AA)
        if not calibrated:
            cv2.putText(frame, "Sit up straight and press 'c'", (10, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 1, cv2.LINE_AA)
        
        cv2.imshow('PostureGuru: AI Posture Monitor', frame)
        
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break
            
    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
