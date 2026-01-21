import cv2
import mediapipe as mp
import math

# --- Main Detection Logic ---

def recognize_gesture(hand_landmarks):
    """
    Recognizes a specific gesture based on the hand landmarks.
    This function contains the core logic for identifying gestures, with improved
    accuracy and ordering to prevent misclassification.
    """
    # Landmark IDs for key points on the hand
    thumb_tip_id = 4
    index_tip_id = 8
    middle_tip_id = 12
    ring_tip_id = 16
    pinky_tip_id = 20

    # Get landmark coordinates from the hand_landmarks object
    landmarks = hand_landmarks.landmark

    # --- Gesture Recognition Rules ---

    # Helper function to check if fingers are extended (pointing up)
    def is_finger_up(tip_id, pip_id):
        # A finger is considered "up" if its tip's y-coordinate is less than its PIP joint's y-coordinate.
        # In image coordinates, a lower y-value means higher up on the screen.
        return landmarks[tip_id].y < landmarks[pip_id].y

    # Check the status of each of the four main fingers
    index_finger_up = is_finger_up(index_tip_id, index_tip_id - 2)
    middle_finger_up = is_finger_up(middle_tip_id, middle_tip_id - 2)
    ring_finger_up = is_finger_up(ring_tip_id, ring_tip_id - 2)
    pinky_finger_up = is_finger_up(pinky_tip_id, pinky_tip_id - 2)
    
    # A simple check for the thumb's vertical position.
    thumb_up = is_finger_up(thumb_tip_id, thumb_tip_id - 2)

    # --- Apply Rules to Identify Gestures (Ordered from most to least specific) ---

    # I Love You: Pinky, Index, and Thumb are up. Middle and Ring are down. This is very specific.
    if pinky_finger_up and index_finger_up and thumb_up and not middle_finger_up and not ring_finger_up:
         return "I Love You"
    
    # --- This is the corrected, working code ---
    # We remove the "not thumb_up" check because it's unreliable for this gesture.
    # The state of the other four fingers is specific enough.
    if middle_finger_up and not index_finger_up and not ring_finger_up and not pinky_finger_up:
        return "Fuck You"

    # OK Sign: Check the distance between thumb tip and index finger tip, with other three fingers up.
    thumb_tip_pos = landmarks[thumb_tip_id]
    index_tip_pos = landmarks[index_tip_id]
    distance = math.sqrt((thumb_tip_pos.x - index_tip_pos.x)**2 + (thumb_tip_pos.y - index_tip_pos.y)**2)
    if distance < 0.05 and middle_finger_up and ring_finger_up and pinky_finger_up:
        return "OK"

    # Open Hand (Hello / B): All four main fingers are up.
    if index_finger_up and middle_finger_up and ring_finger_up and pinky_finger_up:
        return "Hello / B"

    # Victory/Peace Sign: Index and Middle fingers are up, others are down.
    if index_finger_up and middle_finger_up and not ring_finger_up and not pinky_finger_up:
        return "Victory / Peace"
    
    # Check if the four main fingers are down, which is common for both Fist and Thumbs Up.
    four_fingers_down = not index_finger_up and not middle_finger_up and not ring_finger_up and not pinky_finger_up
    
    if four_fingers_down:
        # A true "Thumbs Up" has the thumb extended away from the hand
        # and its tip should be higher than the index finger knuckle.
        
        # Condition 1: Stricter "Up" Check - Is the thumb tip higher than the index finger knuckle?
        index_knuckle_pos = landmarks[index_tip_id - 3] # Landmark 5 is the index finger knuckle
        thumb_is_properly_up = landmarks[thumb_tip_id].y < index_knuckle_pos.y

        # Condition 2: Distance Check - Is the thumb extended away from the hand?
        index_pip_pos = landmarks[index_tip_id - 2]
        dist_thumb_index = math.sqrt((thumb_tip_pos.x - index_pip_pos.x)**2 + (thumb_tip_pos.y - index_pip_pos.y)**2)
        # We set a threshold for how far the thumb must be from the index finger.
        # This value (0.13) may need tuning depending on hand size and camera distance.
        thumb_is_extended = dist_thumb_index > 0.13 

        if thumb_is_properly_up and thumb_is_extended:
            return "Thumbs Up"
        else:
            # If the thumb isn't properly up and extended, it's a fist.
            return "Fist / A"

    # If no other gesture is matched, return a default message.
    return "Gesture Not Recognized"


# --- Main Application Setup ---

def main():
    # Initialize MediaPipe Hands solution
    mp_hands = mp.solutions.hands
    hands = mp_hands.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)
    mp_drawing = mp.solutions.drawing_utils

    # Initialize Webcam
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    # Main loop to process video frames
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignoring empty camera frame.")
            continue

        # Flip the image horizontally for a natural, mirror-like view
        image = cv2.flip(image, 1)

        # Convert the BGR image to RGB for MediaPipe processing
        rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Process the image to find hand landmarks
        results = hands.process(rgb_image)

        gesture_name = ""
        # If hands are detected, draw landmarks and recognize the gesture
        if results.multi_hand_landmarks:
            for hand_landmarks in results.multi_hand_landmarks:
                # Draw the landmarks and connections on the image
                mp_drawing.draw_landmarks(
                    image, hand_landmarks, mp_hands.HAND_CONNECTIONS)
                
                # Recognize the gesture using our custom logic
                gesture_name = recognize_gesture(hand_landmarks)

        # Display the recognized gesture name on the screen
        cv2.putText(image, gesture_name, (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3, cv2.LINE_AA)

        # Show the final image in a window
        cv2.imshow('Sign Language Detector', image)

        # Allow the user to quit by pressing 'q'
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

    # Release all resources
    cap.release()
    cv2.destroyAllWindows()
    hands.close()

# This is the standard entry point for a Python script
if __name__ == "__main__":
    main()