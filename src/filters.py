import cv2
import numpy as np

class FilterProcessor:
    # List of available filter presets
    FILTERS = ["Normal", "B&W", "Vintage Sepia", "Warm Glow", "Cool Cyber"]

    @staticmethod
    def apply_filter(frame, filter_name):
        if filter_name == "Normal":
            return frame.copy()

        elif filter_name == "B&W":
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

        elif filter_name == "Vintage Sepia":
            sepia_kernel = np.array([
                [0.272, 0.534, 0.131],
                [0.349, 0.686, 0.168],
                [0.393, 0.769, 0.189]
            ])
            sepia_frame = cv2.transform(frame, sepia_kernel)
            return np.clip(sepia_frame, 0, 255).astype(np.uint8)

        elif filter_name == "Warm Glow":
            # Increase red/yellow channels slightly
            warm_frame = frame.astype(np.float32)
            warm_frame[:, :, 2] = np.clip(warm_frame[:, :, 2] * 1.15, 0, 255) # Red
            warm_frame[:, :, 1] = np.clip(warm_frame[:, :, 1] * 1.05, 0, 255) # Green
            return warm_frame.astype(np.uint8)

        elif filter_name == "Cool Cyber":
            # Boost blue/cyan channels
            cool_frame = frame.astype(np.float32)
            cool_frame[:, :, 0] = np.clip(cool_frame[:, :, 0] * 1.25, 0, 255) # Blue
            cool_frame[:, :, 1] = np.clip(cool_frame[:, :, 1] * 1.10, 0, 255) # Green
            return cool_frame.astype(np.uint8)

        return frame