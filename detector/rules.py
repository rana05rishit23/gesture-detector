import math
from config import config


def recognize_gesture(hand_landmarks):
    """
    Recognizes a specific gesture based on the hand landmarks.
    """

    thumb_tip_id = 4
    index_tip_id = 8
    middle_tip_id = 12
    ring_tip_id = 16
    pinky_tip_id = 20

    landmarks = hand_landmarks.landmark

    def is_finger_up(tip_id, pip_id):
        return landmarks[tip_id].y < landmarks[pip_id].y

    index_finger_up = is_finger_up(index_tip_id, index_tip_id - 2)
    middle_finger_up = is_finger_up(middle_tip_id, middle_tip_id - 2)
    ring_finger_up = is_finger_up(ring_tip_id, ring_tip_id - 2)
    pinky_finger_up = is_finger_up(pinky_tip_id, pinky_tip_id - 2)
    thumb_up = is_finger_up(thumb_tip_id, thumb_tip_id - 2)

    # I Love You
    if (
        pinky_finger_up
        and index_finger_up
        and thumb_up
        and not middle_finger_up
        and not ring_finger_up
    ):
        return "I Love You"

    # Middle finger
    if middle_finger_up and not index_finger_up and not ring_finger_up and not pinky_finger_up:
        return "Fuck You"

    # OK sign
    thumb_tip_pos = landmarks[thumb_tip_id]
    index_tip_pos = landmarks[index_tip_id]
    distance = math.sqrt(
        (thumb_tip_pos.x - index_tip_pos.x) ** 2
        + (thumb_tip_pos.y - index_tip_pos.y) ** 2
    )
    if (
        distance < config.OK_DISTANCE_THRESHOLD
        and middle_finger_up
        and ring_finger_up
        and pinky_finger_up
    ):
        return "OK"

    # Open hand
    if index_finger_up and middle_finger_up and ring_finger_up and pinky_finger_up:
        return "Hello / B"

    # Victory / Peace
    if index_finger_up and middle_finger_up and not ring_finger_up and not pinky_finger_up:
        return "Victory / Peace"

    # Thumb up / Fist
    four_fingers_down = (
        not index_finger_up
        and not middle_finger_up
        and not ring_finger_up
        and not pinky_finger_up
    )

    if four_fingers_down:
        index_knuckle_pos = landmarks[index_tip_id - 3]
        thumb_is_properly_up = landmarks[thumb_tip_id].y < index_knuckle_pos.y

        index_pip_pos = landmarks[index_tip_id - 2]
        dist_thumb_index = math.sqrt(
            (thumb_tip_pos.x - index_pip_pos.x) ** 2
            + (thumb_tip_pos.y - index_pip_pos.y) ** 2
        )
        thumb_is_extended = dist_thumb_index > config.THUMB_EXTENSION_THRESHOLD

        if thumb_is_properly_up and thumb_is_extended:
            return "Thumbs Up"
        else:
            return "Fist / A"

    return "Gesture Not Recognized"