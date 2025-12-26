import requests
import os
from config.app_config import AppConfig

class FileService:
    def download_file(self, url: str, filename: str) -> str:
        """
        Downloads a file from a URL to the temp directory.
        Returns the absolute path of the downloaded file.
        """
        file_path = os.path.join(AppConfig.TEMP_DIR, filename)
        
        # Don't download if it already exists (caching)
        if os.path.exists(file_path):
            print(f"[FileService] File {filename} already exists. Using cache.")
            return file_path

        print(f"[FileService] Downloading from {url}...")
        try:
            response = requests.get(url, stream=True)
            response.raise_for_status()
            
            with open(file_path, 'wb') as f:
                for chunk in response.iter_content(chunk_size=8192):
                    f.write(chunk)
            
            print("[FileService] Download complete.")
            return file_path
        except Exception as e:
            print(f"[FileService] Error downloading: {e}")
            raise e

    def cleanup(self, filepath: str):
        """Deletes the temporary file to free up space."""
        if os.path.exists(filepath):
            os.remove(filepath)
            print(f"[FileService] Cleaned up {filepath}")