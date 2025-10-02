# 🖐️ Virtual Air Drawing (Hand Gesture Drawing using Webcam)

## 📌 Project Summary

This project is a computer vision application where a user can draw on the screen using their index finger in front of a webcam. It uses hand tracking (via Google's MediaPipe library) to detect the user's hand in real-time. The fingertip acts like a "virtual pen" (like chalk on a blackboard), and the drawing is displayed live on the video feed.

## 🛠️ Core Features

- **Live Webcam Feed** – Captures real-time video from the computer's camera.
- **Hand Tracking** – Detects hand landmarks using MediaPipe.
- **Index Finger Detection** – Tracks the index fingertip (landmark ID = 8).
- **Drawing Mechanism** – Draws lines on a transparent canvas as the finger moves.
- **Overlay Display** – Merges the drawing with the camera feed for visualization.
- **On-screen Instructions** – Clear user guidance displayed on the video feed.

## 🎮 Controls

### Virtual Draw Application (`virtual_draw.py`)
- **Mode Selection & Drawing** – Use ONE hand:
  - Show 1 finger to enter DRAWING mode
  - Show 2 fingers to enter ERASING mode
  - Show 3 or more fingers to STOP drawing/erasing
- **Larger Canvas** – 1280x720 resolution with extended drawing area
- **Change Color** – Press `n` to cycle through colors (with feedback)
- **Change Brush Size** – Press `b` to cycle through brush sizes (with feedback)
- **Save Drawing** – Press `s` to save your drawing as a PNG file (with feedback)
- **Clear Canvas** – Press `c` to clear the drawing (with feedback)
- **Exit Program** – Press `Esc` to exit the program

## 🧑‍💻 Technologies & Libraries

### Language
- Python 3.11

### Libraries
- `opencv-python` → For webcam access, image processing, and drawing
- `mediapipe` → For hand tracking and fingertip detection
- `numpy` → For efficient array operations

## 🔮 Possible Extensions (Future Work)

1. **Multiple pen colors** (switch with keyboard keys)
2. **Eraser mode** (clear part of drawing using thumb gesture)
3. **Save drawings as an image file**
4. **Multi-hand support** (draw with both hands)
5. **Gesture-based commands** (e.g., pinch to change color)
6. **Adjustable brush size** (based on hand gesture)

## 🎯 Purpose

- Demonstrates human-computer interaction using vision-based gesture control
- Great starting project for AI + Computer Vision beginners
- Can evolve into virtual classroom tools, AR apps, or creative drawing software

## ▶️ How to Run

1. Make sure you have Python installed (3.7 or higher recommended)
2. Install the required libraries:
   ```
   pip install opencv-python mediapipe numpy
   ```
3. Run the application:
   ```
   python virtual_draw.py
   ```

## 📝 Implementation Details

The application works by:

1. Capturing video from the webcam
2. Using MediaPipe to detect hand landmarks in each frame
3. Tracking the index fingertip (landmark #8) position
4. Drawing lines between consecutive fingertip positions on a separate canvas
5. Overlaying the drawing canvas on the webcam feed
6. Providing eraser functionality by detecting when thumb and index finger are close together

The drawing canvas is separate from the camera feed to preserve the drawing while updating the video, creating a persistent drawing experience.