# PostureGuru: AI-Powered Workspace Posture Corrector

![PostureGuru Demo](https://via.placeholder.com/640x480?text=PostureGuru+AI+Monitor)

**PostureGuru** is a real-world Computer Vision application designed to solve the growing health problem of "Tech Neck" and poor seating ergonomics among professionals and students. 

Using **Mediapipe Pose** and **OpenCV**, PostureGuru monitors your shoulder-to-neck alignment in real-time and provides instant desktop notifications if it detects sustained poor posture.

## 🚀 Features
- **Real-time Pose Tracking**: Uses deep learning pose estimation to track key landmarks.
- **Dynamic Posture Scoring**: Calculates neck angles and torso alignment.
- **Smart Notification System**: Alerts you via desktop popups after 5 seconds of poor posture.
- **Visual Overlay**: Real-time feedback window showing "Good" vs "Bad" posture status.

## 🛠️ Installation & Setup

1. **Clone the repository**:
   ```bash
   git clone https://github.com/your-username/PostureGuru.git
   cd PostureGuru
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python main.py
   ```

## 📋 How to Use
- **Positioning**: Ensure your webcam is at eye level and can see your head and shoulders.
- **Initial Setup**: Sit up straight when you start the script.
- **Feedback**: 
  - **Green Overlay**: Good Posture.
  - **Red Overlay**: Bad Posture (slouching or head forward).
- **Quit**: Press `q` in the camera window to exit.

## 🏗️ Technical Details
- **Mediapipe**: Used for robust, real-time human landmark detection.
- **OpenCV**: Handles video capturing, image processing, and visual feedback.
- **Plyer**: Provides cross-platform desktop notification support.
- **Geometry Logic**: Trignometric calculation of neck tilt and vertical displacement.

## 📝 License
MIT License
