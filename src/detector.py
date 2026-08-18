import os
import cv2
import numpy as np
import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision
import config

class DualDetector:
    def __init__(self):
        face_path = os.path.join(config.ASSETS_DIR, "face_landmarker.task")
        gesture_path = os.path.join(config.ASSETS_DIR, "gesture_recognizer.task")

        # Face Landmarker Setup
        face_options = vision.FaceLandmarkerOptions(
            base_options=mp_python.BaseOptions(model_asset_path=face_path),
            output_face_blendshapes=True,
            num_faces=1
        )
        self.face_landmarker = vision.FaceLandmarker.create_from_options(face_options)

        # Gesture Recognizer Setup
        gesture_options = vision.GestureRecognizerOptions(
            base_options=mp_python.BaseOptions(model_asset_path=gesture_path),
            num_hands=1,
            min_hand_detection_confidence=0.3,
            min_hand_presence_confidence=0.3,
            min_tracking_confidence=0.3
        )
        self.gesture_recognizer = vision.GestureRecognizer.create_from_options(gesture_options)

    def classify_gesture_from_landmarks(self, landmarks):
        if not landmarks:
            return "None"

        index_ext = landmarks[8].y < landmarks[6].y
        middle_ext = landmarks[12].y < landmarks[10].y
        ring_ext = landmarks[16].y < landmarks[14].y
        pinky_ext = landmarks[20].y < landmarks[18].y

        # Victory / Peace Sign (Index & Middle UP)
        if index_ext and middle_ext and not ring_ext and not pinky_ext:
            return "Victory"

        # Open Palm (All 4 main fingers extended UP)
        if index_ext and middle_ext and ring_ext and pinky_ext:
            return "Open_Palm"

        return "None"

    def process_frame(self, frame):
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

        # 1. Process Face & Emotion Blendshapes
        face_result = self.face_landmarker.detect(mp_image)
        is_smiling = False
        smile_score = 0.0
        emotion = "Neutral"

        if face_result.face_blendshapes:
            blendshapes = {b.category_name: b.score for b in face_result.face_blendshapes[0]}
            
            smile_left = blendshapes.get("mouthSmileLeft", 0.0)
            smile_right = blendshapes.get("mouthSmileRight", 0.0)
            smile_score = (smile_left + smile_right) / 2.0
            
            jaw_open = blendshapes.get("jawOpen", 0.0)
            brow_inner_up = blendshapes.get("browInnerUp", 0.0)

            # Emotion Rules
            if smile_score > 0.35:
                is_smiling = True
                emotion = "Happy 😊"
            elif jaw_open > 0.35:
                emotion = "Surprised 😮"
            elif brow_inner_up > 0.4:
                emotion = "Focused / Curious 🤔"

        # 2. Process Hand Gesture
        gesture_result = self.gesture_recognizer.recognize(mp_image)
        gesture_name = "None"
        hand_landmarks = None

        if gesture_result.hand_landmarks and len(gesture_result.hand_landmarks) > 0:
            hand_landmarks = gesture_result.hand_landmarks[0]
            gesture_name = self.classify_gesture_from_landmarks(hand_landmarks)

        return is_smiling, smile_score, emotion, gesture_name, hand_landmarks