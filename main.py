import os
import time
import cv2
import config
from src.camera import Camera
from src.detector import DualDetector
from src.filters import FilterProcessor
from src.overlay import OverlayManager

def main():
    if not os.path.exists(config.OUTPUTS_DIR):
        os.makedirs(config.OUTPUTS_DIR)

    cam = Camera()
    detector = DualDetector()
    
    is_counting_down = False
    countdown_start_time = 0
    current_filter_index = 0

    print("Smart Photo Booth Running. Press 'f' or 'SPACE' to switch filters, 'q' to exit.")

    while True:
        frame, success = cam.get_frame()
        if not success:
            break

        is_smiling, smile_score, emotion, gesture_name, hand_landmarks = detector.process_frame(frame)
        current_time = time.time()

        # Open Palm cancels active countdown
        if gesture_name == "Open_Palm" and is_counting_down:
            is_counting_down = False

        # Photo trigger (Smile or Victory pose)
        if (is_smiling or gesture_name == "Victory") and not is_counting_down:
            is_counting_down = True
            countdown_start_time = current_time

        # Apply active filter
        active_filter_name = FilterProcessor.FILTERS[current_filter_index]
        processed_frame = FilterProcessor.apply_filter(frame, active_filter_name)

        if is_counting_down:
            elapsed = time.time() - countdown_start_time
            seconds_remaining = config.COUNTDOWN_SECONDS - int(elapsed)

            if seconds_remaining > 0:
                processed_frame = OverlayManager.draw_countdown(processed_frame, seconds_remaining)
            else:
                timestamp = time.strftime("%Y%m%d_%H%M%S")
                filename = f"photo_{active_filter_name.lower().replace(' ', '_')}_{timestamp}.png"
                filepath = os.path.join(config.OUTPUTS_DIR, filename)
                
                cv2.imwrite(filepath, processed_frame)
                
                flash_frame = 255 * (processed_frame * 0 + 1)
                cv2.imshow("Smart Photo Booth", flash_frame.astype('uint8'))
                cv2.waitKey(120)
                
                is_counting_down = False

        # Draw hand skeleton overlay
        processed_frame = OverlayManager.draw_hand_landmarks(processed_frame, hand_landmarks)

        # Draw HUD overlays
        display_frame = OverlayManager.draw_hud(
            processed_frame, is_smiling, smile_score, emotion, gesture_name, active_filter_name, is_counting_down
        )

        cv2.imshow("Smart Photo Booth", display_frame)

        # Key controls
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('f') or key == 32:  # 'f' key or SPACEBAR toggles filters
            current_filter_index = (current_filter_index + 1) % len(FilterProcessor.FILTERS)

    cam.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()