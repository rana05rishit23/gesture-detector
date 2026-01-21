import cv2


def draw_gesture_label(image, text: str, fps: float | None = None):
    cv2.putText(
        image,
        text,
        (50, 50),
        cv2.FONT_HERSHEY_SIMPLEX,
        1.5,
        (0, 0, 255),
        3,
        cv2.LINE_AA,
    )
    if fps is not None:
        cv2.putText(
            image,
            f"FPS: {fps:.1f}",
            (50, 90),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2,
            cv2.LINE_AA,
        )