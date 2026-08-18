import cv2

class Camera:
    def __init__(self, camera_index=0):
        # Open default webcam (0)
        self.cap = cv2.VideoCapture(camera_index)
        
        # Set resolution to 1280x720 for crisp output
        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    def get_frame(self):
        success, frame = self.cap.read()
        if not success:
            return None, False
        
        # Mirror image horizontally for natural photobooth feel
        frame = cv2.flip(frame, 1)
        return frame, True

    def release(self):
        if self.cap.isOpened():
            self.cap.release()