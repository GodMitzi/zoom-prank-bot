# Zoom Prank Bot - Configuration
import os

# Web server
HOST = "127.0.0.1"
PORT = 5000
DEBUG = True

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, "uploads")
AUDIO_CACHE = os.path.join(BASE_DIR, "audio_cache")
PROFILE_IMAGES = os.path.join(BASE_DIR, "profile_images")

# Ensure directories exist
for folder in [UPLOAD_FOLDER, AUDIO_CACHE, PROFILE_IMAGES]:
    os.makedirs(folder, exist_ok=True)
