# Real-Time Hand Gesture Recognition

A modular, real-time hand gesture input system built with Python, OpenCV, and MediaPipe. It uses configurable rule-based classification to recognize common hand gestures from a webcam feed.

## Features

- Real-time gesture recognition using MediaPipe hand landmarks.
- Rule-based `GestureClassifier` abstraction (easy to swap with ML later).
- Configurable thresholds (no magic numbers) in `config/config.py`.
- Temporal smoothing for stable on-screen gesture labels.
- Basic performance instrumentation with FPS overlay.
- Unit-tested gesture rules independent of camera/MediaPipe.

## Project Structure

```text
gesture_detector/
├── camera/
│   └── webcam.py
├── detector/
│   ├── gesture_classifier.py
│   └── rules.py
├── ui/
│   └── overlay.py
├── config/
│   └── config.py
├── tests/
│   └── test_gestures.py
└── main.py