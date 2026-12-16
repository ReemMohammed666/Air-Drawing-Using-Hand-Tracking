# Air Drawing Using Hand Tracking

## Project Overview
Air Drawing Using Hand Tracking is a real-time computer vision application developed using Python. It allows users to draw in the air by moving their index finger in front of a webcam, without needing a physical drawing device.

The application detects and tracks hand landmarks using MediaPipe, identifies the index fingertip, and uses OpenCV to convert hand movements into continuous drawings displayed on the screen.

## Features
- Real-time hand detection and tracking.
- Index fingertip position detection.
- Drawing through natural hand movements.
- Live visualization using a webcam.
- Clear the drawing canvas.
- Simple keyboard controls.

## Technologies Used
- Python
- OpenCV
- MediaPipe
- NumPy
- Computer Vision

## Project Structure
- `air_drawing.py` – Main application responsible for air drawing.
- `hand_tracking.py` – Detects and tracks hand landmarks.
- `camera_test.py` – Tests webcam functionality.

## Requirements
Install the required Python libraries:

```bash
pip install opencv-python mediapipe numpy
```

## How to Run
1. Clone or download this repository.
2. Install the required libraries.
3. Make sure your webcam is connected.
4. Run the main application:

```bash
python air_drawing.py
```

## Controls
- Press `C` to clear the canvas.
- Press `Q` to quit the application.

## Purpose
This project explores the practical application of computer vision and real-time hand tracking to create a touch-free interactive drawing experience.

---

**Developed by Reem Mohammed**
