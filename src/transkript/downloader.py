"""TikTok video downloader module using yt-dlp"""

import os
import yt_dlp
from pathlib import Path
from typing import Optional


class TikTokDownloader:
    """Download TikTok videos using yt-dlp"""

    def __init__(self, output_dir: str = "downloads"):
        """Initialize the downloader with an output directory

        Args:
            output_dir: Directory to save downloaded videos
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def download(self, url: str, filename: Optional[str] = None) -> str:
        """Download a TikTok video from URL

        Args:
            url: TikTok video URL
            filename: Optional custom filename (without extension)

        Returns:
            Path to the downloaded video file

        Raises:
            Exception: If download fails
        """
        if filename:
            output_template = str(self.output_dir / f"{filename}.%(ext)s")
        else:
            output_template = str(self.output_dir / "%(id)s.%(ext)s")

        ydl_opts = {
            'format': 'best',
            'outtmpl': output_template,
            'quiet': False,
            'no_warnings': False,
            'extract_flat': False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                video_id = info.get('id', 'video')
                ext = info.get('ext', 'mp4')

                if filename:
                    downloaded_file = self.output_dir / f"{filename}.{ext}"
                else:
                    downloaded_file = self.output_dir / f"{video_id}.{ext}"

                return str(downloaded_file)
        except Exception as e:
            raise Exception(f"Failed to download video: {str(e)}")

    def get_video_info(self, url: str) -> dict:
        """Extract video information without downloading

        Args:
            url: TikTok video URL

        Returns:
            Dictionary containing video metadata
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                return {
                    'title': info.get('title', 'Unknown'),
                    'uploader': info.get('uploader', 'Unknown'),
                    'duration': info.get('duration', 0),
                    'description': info.get('description', ''),
                }
        except Exception as e:
            raise Exception(f"Failed to extract video info: {str(e)}")
