import PIL.Image

if not hasattr(PIL.Image, 'ANTIALIAS'):
    PIL.Image.ANTIALIAS = PIL.Image.LANCZOS

from moviepy.editor import VideoFileClip, vfx
from config.app_config import AppConfig
import os

class VideoService:
    def process_short(self, input_path: str, start_time: str, output_name: str):
        """
        Crops, trims, and resizes the video into a vertical Short.
        """
        try:
            print(f"[VideoService] Processing clip starting at {start_time}...")
            
            # Load Video
            clip = VideoFileClip(input_path)
            
            # 1. Cut the segment
            # subclip handles "00:00:00" strings automatically
            clip = clip.subclip(start_time) 
            
            # Ensure we don't exceed max duration
            if clip.duration > AppConfig.SHORTS_DURATION:
                clip = clip.subclip(0, AppConfig.SHORTS_DURATION)

            # 2. Smart Center Crop (9:16 Ratio)
            target_ratio = 9 / 16
            current_ratio = clip.w / clip.h

            if current_ratio > target_ratio:
                # Wide video -> Crop sides
                new_width = clip.h * target_ratio
                clip = clip.crop(x1=clip.w/2 - new_width/2, width=new_width, height=clip.h)
            
            # 3. Resize to HD Vertical
            clip = clip.resize(height=AppConfig.TARGET_HEIGHT)

            # 4. Save
            output_path = os.path.join(AppConfig.OUTPUT_DIR, output_name)
            clip.write_videofile(
                output_path, 
                codec='libx264', 
                audio_codec='aac', 
                fps=AppConfig.FPS,
                verbose=False,
                logger=None 
            )
            
            # Close to release memory
            clip.close()
            print(f"[VideoService] Saved: {output_path}")
            return output_path

        except Exception as e:
            print(f"[VideoService] Error processing video: {e}")
            return None