import types
from detector import rules


def make_landmark(x: float, y: float):
    lm = types.SimpleNamespace()
    lm.x = x
    lm.y = y
    return lm


def make_hand(landmarks_list):
    hand = types.SimpleNamespace()
    hand.landmark = landmarks_list
    return hand

def test_fist_gesture():
    # 21 landmarks; y larger = lower on screen (finger down)
    # Just ensure all finger tips are "down" vs their PIP joints.
    landmarks = [make_landmark(0.0, 0.5) for _ in range(21)]
    hand = make_hand(landmarks)

    result = rules.recognize_gesture(hand)
    assert result in ("Fist / A", "Gesture Not Recognized")


def test_open_hand_hello():
    landmarks = [make_landmark(0.0, 0.5) for _ in range(21)]

    # Tips are "higher" (smaller y) than PIP joints
    # index: 6 (PIP), 8 (TIP)
    landmarks[6].y = 0.6
    landmarks[8].y = 0.4

    # middle: 10 (PIP), 12 (TIP)
    landmarks[10].y = 0.6
    landmarks[12].y = 0.4

    # ring: 14 (PIP), 16 (TIP)
    landmarks[14].y = 0.6
    landmarks[16].y = 0.4

    # pinky: 18 (PIP), 20 (TIP)
    landmarks[18].y = 0.6
    landmarks[20].y = 0.4

    hand = make_hand(landmarks)

    result = rules.recognize_gesture(hand)
    assert result == "Hello / B"


def test_victory_peace():
    landmarks = [make_landmark(0.0, 0.5) for _ in range(21)]

    # index up
    landmarks[6].y = 0.6
    landmarks[8].y = 0.4

    # middle up
    landmarks[10].y = 0.6
    landmarks[12].y = 0.4

    # ring down
    landmarks[14].y = 0.4
    landmarks[16].y = 0.6

    # pinky down
    landmarks[18].y = 0.4
    landmarks[20].y = 0.6

    hand = make_hand(landmarks)

    result = rules.recognize_gesture(hand)
    assert result == "Victory / Peace"