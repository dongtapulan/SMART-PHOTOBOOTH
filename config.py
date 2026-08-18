import os

# Base Directory Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
OUTPUTS_DIR = os.path.join(BASE_DIR, "outputs")

# Photobooth Settings
COUNTDOWN_SECONDS = 3
FRAME_WIDTH = 1280
FRAME_HEIGHT = 720