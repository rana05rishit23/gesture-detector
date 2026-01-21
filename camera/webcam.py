import cv2


def open_webcam(index: int = 0):
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError("Error: Could not open webcam.")
    return cap