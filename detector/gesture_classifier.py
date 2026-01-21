from abc import ABC, abstractmethod
from . import rules


class GestureResult:
    def __init__(self, name: str, confidence: float):
        self.name = name
        self.confidence = confidence


class GestureClassifier(ABC):
    @abstractmethod
    def classify(self, hand_landmarks):
        """Return a GestureResult given hand landmarks."""
        raise NotImplementedError


class RuleBasedClassifier(GestureClassifier):
    def classify(self, hand_landmarks):
        name = rules.recognize_gesture(hand_landmarks)
        # Simple confidence heuristic: high if a specific gesture, lower if default
        confidence = 0.9 if name != "Gesture Not Recognized" else 0.3
        return GestureResult(name=name, confidence=confidence)