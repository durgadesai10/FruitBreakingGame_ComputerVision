import cv2

# Global variable to store hand tracker
_hand_tracker = None

def initialize_tracker():
    """Initialize hand tracker with mediapipe (lazy loading)"""
    global _hand_tracker
    
    if _hand_tracker is not None:
        return _hand_tracker
    
    print("Loading mediapipe (this may take a moment)...")
    try:
        import mediapipe as mp
        mp_hands = mp.solutions.hands
        _hand_tracker = mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=1,
            min_detection_confidence=0.5
        )
        print("Mediapipe loaded successfully!")
        return _hand_tracker
    except Exception as e:
        print(f"Error initializing mediapipe: {e}")
        raise RuntimeError("Failed to initialize hand tracking. Please reinstall mediapipe: pip install --upgrade mediapipe")

def get_hand_position(frame, hands):
    """Get hand position from frame"""
    if hands is None:
        return None
    
    try:
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        results = hands.process(frame_rgb)
        
        if results.multi_hand_landmarks:
            hand_landmarks = results.multi_hand_landmarks[0]
            index_finger = hand_landmarks.landmark[8]  # Index finger tip
            h, w, _ = frame.shape
            return (int(index_finger.x * w), int(index_finger.y * h))
        return None
    except Exception as e:
        print(f"Error detecting hand: {e}")
        return None