import cv2

class OverlayManager:
    HAND_CONNECTIONS = [
        (0, 1), (1, 2), (2, 3), (3, 4),        # Thumb
        (0, 5), (5, 6), (6, 7), (7, 8),        # Index
        (5, 9), (9, 10), (10, 11), (11, 12),   # Middle
        (9, 13), (13, 14), (14, 15), (15, 16), # Ring
        (13, 17), (0, 17), (17, 18), (18, 19), (19, 20) # Pinky
    ]

    @staticmethod
    def draw_hand_landmarks(frame, hand_landmarks):
        if not hand_landmarks:
            return frame

        h, w, _ = frame.shape
        points = [(int(lm.x * w), int(lm.y * h)) for lm in hand_landmarks]

        for start_idx, end_idx in OverlayManager.HAND_CONNECTIONS:
            cv2.line(frame, points[start_idx], points[end_idx], (0, 255, 255), 2, cv2.LINE_AA)

        for pt in points:
            cv2.circle(frame, pt, 4, (0, 165, 255), -1, cv2.LINE_AA)

        return frame

    @staticmethod
    def draw_hud(frame, is_smiling, smile_score, emotion, gesture_name, filter_name, countdown_active):
        h, w, _ = frame.shape
        
        # Header Box
        overlay = frame.copy()
        cv2.rectangle(overlay, (0, 0), (w, 110), (15, 15, 15), -1)
        cv2.addWeighted(overlay, 0.65, frame, 0.35, 0, frame)

        # Dynamic Status Banner
        if countdown_active:
            status_text = "COUNTDOWN STARTED..."
            status_color = (0, 255, 255)
        elif is_smiling or gesture_name == "Victory":
            status_text = "TRIGGER DETECTED!"
            status_color = (0, 255, 127)
        else:
            status_text = "SMILE OR SHOW PEACE SIGN (Victory)"
            status_color = (255, 200, 0)

        # Main Status Title
        cv2.putText(frame, status_text, (25, 40), cv2.FONT_HERSHEY_DUPLEX, 0.85, status_color, 2, cv2.LINE_AA)
        
        # Emotion, Gesture & Filter Bar
        info_str = f"Emotion: {emotion}  |  Filter: {filter_name}  |  Smile: {int(smile_score * 100)}%"
        cv2.putText(frame, info_str, (25, 80), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (220, 220, 220), 1, cv2.LINE_AA)

        # Bottom Controls Guide Bar
        cv2.rectangle(frame, (0, h - 35), (w, h), (20, 20, 20), -1)
        guide_text = "Triggers: Victory / Smile = Snap | Open_Palm = Cancel | [F / SPACE] = Cycle Filter"
        cv2.putText(frame, guide_text, (20, h - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.45, (180, 180, 180), 1, cv2.LINE_AA)

        return frame

    @staticmethod
    def draw_countdown(frame, seconds_left):
        h, w, _ = frame.shape
        text = str(seconds_left)
        font = cv2.FONT_HERSHEY_DUPLEX
        
        text_size = cv2.getTextSize(text, font, 6, 12)[0]
        text_x = (w - text_size[0]) // 2
        text_y = (h + text_size[1]) // 2

        cv2.putText(frame, text, (text_x + 4, text_y + 4), font, 6, (0, 0, 0), 16, cv2.LINE_AA)
        cv2.putText(frame, text, (text_x, text_y), font, 6, (0, 230, 255), 12, cv2.LINE_AA)
        return frame