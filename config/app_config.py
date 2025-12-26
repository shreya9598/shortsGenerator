import os

class AppConfig:
    # Video Settings
    TARGET_WIDTH = 1080
    TARGET_HEIGHT = 1920
    SHORTS_DURATION = 60
    FPS = 30
    
    # File Paths
    TEMP_DIR = "temp"
    OUTPUT_DIR = "output"

    @staticmethod
    def setup_directories():
        os.makedirs(AppConfig.TEMP_DIR, exist_ok=True)
        os.makedirs(AppConfig.OUTPUT_DIR, exist_ok=True)