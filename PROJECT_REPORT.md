# Project Report: PostureGuru - AI Posture Correction System

## 1. Problem Statement
In the modern digital age, prolonged screen time has become unavoidable. This has led to a significant increase in musculoskeletal issues, most notably **"Tech Neck"** (forward head posture) and **chronic back pain** due to poor seating ergonomics. 

Many office workers and students are unaware of their posture deteriorating until pain develops. **PostureGuru** aims to solve this by providing a non-intrusive, automated Computer Vision tool that monitors posture in real-time and gently encourages better ergonomics.

## 2. Why It Matters
- **Health Impact**: Chronic poor posture leads to permanent spinal alignment issues, reduced lung capacity, and frequent headaches.
- **Productivity**: Ergonomic comfort is directly linked to focus and sustained productivity.
- **Prevention**: Early intervention through real-time feedback is more effective and cheaper than physical therapy for existing injuries.

## 3. Technical Approach
### Computer Vision Stack
- **OpenCV**: Used for real-time video stream acquisition and visualization.
- **Mediapipe Pose (BlazePose GHUM)**: A high-fidelity human pose tracking solution that provides 33 3D landmarks on the human body from a single RGB frame. 
- **Numpy/Trigonometry**: Used to calculate vectors and angles between key anatomical landmarks (shoulders, ears, and nose).

### Logic Implementation
1. **Landmark Extraction**: Focus on the upper body (Nose, Ears, Shoulders).
2. **Neck Angle Analysis**: Calculated as the angle between the ear-to-shoulder vector and the vertical axis. An angle greater than **30 degrees** indicates significant forward head tilt.
3. **Slouch Detection**: Measured through the vertical distance between the nose and the shoulder line. If this distance drops below a heuristic threshold, it indicates sinking/slouching.
4. **Temporal Smoothing**: To avoid false positives from natural movement, an alert is only triggered if bad posture is sustained for more than **5 seconds**.

## 4. Key Decisions & Rationale
- **Mediapipe over Dlib/HOG**: Chosen for its superior speed and reliability on consumer hardware without requiring a powerful GPU.
- **2D vs 3D Coordinates**: While BlazePose provides 3D landmarks, we primarily utilized 2D coordinates normalized to image scale for simplicity and robustness against varying camera focal lengths.
- **Notification over Sound**: To prevent being annoying in shared office spaces, desktop popups were chosen instead of loud audio beeps.

## 5. Challenges Faced
- **Lighting Variations**: Initial testing failed in low-light environments. We mitigated this by setting `min_detection_confidence` to 0.5.
- **Camera Angles**: The system's accuracy varies based on whether the webcam is positioned laterally or frontally. We optimized it for the standard **frontal view** most common with laptop webcams.
- **False Positives**: Typing or reaching for objects could trigger alerts. We addressed this with a **5-second delay buffer** before notification.

## 6. Key Learnings
- **Heuristics vs ML**: While simple geometric heuristics work well for posture, a fully trained classification model (Random Forest) on posture data could improve sensitivity.
- **Real-time Constraints**: Balancing high-fidelity tracking with low latency is critical for a "background tool" that should not consume excessive CPU.
- **User Experience vs Accuracy**: A system that is too sensitive will be ignored. UX is just as important as the underlying Computer Vision logic.

---
**Course**: Computer Vision (BYOP)
**Deadline**: March 31, 2026
**Submitted by**: [Student Name]
