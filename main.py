import time
import cv2
import mediapipe as mp

from config import config
from camera.webcam import open_webcam
from detector.gesture_classifier import RuleBasedClassifier
from ui.overlay import draw_gesture_label


def main():
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(
        min_detection_confidence=config.MIN_DETECTION_CONFIDENCE,
        min_tracking_confidence=config.MIN_TRACKING_CONFIDENCE,
    )
    mp_drawing = mp.solutions.drawing_utils

    classifier = RuleBasedClassifier()

    cap = open_webcam(0)

    prev_time = time.time()
    fps = 0.0
    last_gesture = ""
    stable_gesture = ""
    stable_count = 0
    STABILITY_FRAMES = 5

    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        image = cv2.flip(image, 1)
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        results = hands.process(rgb_image)

        gesture_name = "No Hand"

        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                mp_drawing.draw_landmarks(
                    image, hand_landmarks, mp_hands.HAND_CONNECTIONS
                )

                result = classifier.classify(hand_landmarks)
                gesture_name = result.name

        # Temporal smoothing: accept gesture only if stable
        if gesture_name == last_gesture:
            stable_count += 1
        else:
            stable_count = 0
            last_gesture = gesture_name

        if stable_count >= STABILITY_FRAMES:
            stable_gesture = gesture_name

        # FPS calculation
        curr_time = time.time()
        fps = 1.0 / (curr_time - prev_time)
        prev_time = curr_time

        draw_gesture_label(image, stable_gesture, fps=fps)

        cv2.imshow("Sign Language Detector", image)

        if cv2.waitKey(5) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    hands.close()


if __name__ == "__main__":
    main()