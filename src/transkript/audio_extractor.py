"""Audio extraction module for converting video to audio"""

import os
from pathlib import Path
from moviepy.editor import VideoFileClip
from typing import Optional


class AudioExtractor:
    """Extract audio from video files"""

    def __init__(self, output_dir: str = "downloads"):
        """Initialize the audio extractor

        Args:
            output_dir: Directory to save extracted audio files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def extract(self, video_path: str, audio_path: Optional[str] = None) -> str:
        """Extract audio from video file

        Args:
            video_path: Path to the video file
            audio_path: Optional custom path for the output audio file

        Returns:
            Path to the extracted audio file

        Raises:
            Exception: If extraction fails
        """
        video_file = Path(video_path)

        if not video_file.exists():
            raise FileNotFoundError(f"Video file not found: {video_path}")

        if audio_path is None:
            audio_path = str(self.output_dir / f"{video_file.stem}.mp3")

        try:
            video = VideoFileClip(str(video_file))
            audio = video.audio

            if audio is None:
                raise Exception("No audio track found in video")

            audio.write_audiofile(audio_path, verbose=False, logger=None)

            video.close()
            audio.close()

            return audio_path
        except Exception as e:
            raise Exception(f"Failed to extract audio: {str(e)}")

    def get_audio_duration(self, video_path: str) -> float:
        """Get the duration of audio in the video

        Args:
            video_path: Path to the video file

        Returns:
            Duration in seconds
        """
        try:
            video = VideoFileClip(video_path)
            duration = video.duration
            video.close()
            return duration
        except Exception as e:
            raise Exception(f"Failed to get audio duration: {str(e)}")
