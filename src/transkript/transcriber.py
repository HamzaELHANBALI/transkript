"""Speech-to-text transcription module using OpenAI Whisper"""

import whisper
import os
from pathlib import Path
from typing import Optional, Literal


class Transcriber:
    """Transcribe audio to text using OpenAI Whisper"""

    AVAILABLE_MODELS = ['tiny', 'base', 'small', 'medium', 'large']

    def __init__(
        self,
        model_name: str = 'base',
        device: Optional[str] = None,
        output_dir: str = "transcriptions"
    ):
        """Initialize the transcriber with a Whisper model

        Args:
            model_name: Whisper model size ('tiny', 'base', 'small', 'medium', 'large')
            device: Device to run inference on ('cpu', 'cuda'). Auto-detected if None
            output_dir: Directory to save transcription files
        """
        if model_name not in self.AVAILABLE_MODELS:
            raise ValueError(
                f"Invalid model name. Choose from: {', '.join(self.AVAILABLE_MODELS)}"
            )

        self.model_name = model_name
        self.model = whisper.load_model(model_name, device=device)
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def transcribe(
        self,
        audio_path: str,
        language: Optional[str] = None,
        task: Literal['transcribe', 'translate'] = 'transcribe'
    ) -> dict:
        """Transcribe audio file to text

        Args:
            audio_path: Path to the audio file
            language: Language code (e.g., 'en', 'es'). Auto-detected if None
            task: 'transcribe' or 'translate' (translate to English)

        Returns:
            Dictionary containing transcription results with keys:
            - text: Full transcription text
            - segments: List of segments with timestamps
            - language: Detected/specified language
        """
        audio_file = Path(audio_path)

        if not audio_file.exists():
            raise FileNotFoundError(f"Audio file not found: {audio_path}")

        try:
            result = self.model.transcribe(
                str(audio_file),
                language=language,
                task=task,
                verbose=False
            )

            return {
                'text': result['text'].strip(),
                'segments': result['segments'],
                'language': result['language']
            }
        except Exception as e:
            raise Exception(f"Failed to transcribe audio: {str(e)}")

    def save_transcription(
        self,
        transcription: dict,
        output_path: Optional[str] = None,
        format: Literal['txt', 'srt', 'json'] = 'txt'
    ) -> str:
        """Save transcription to file

        Args:
            transcription: Transcription result dictionary
            output_path: Custom output path. Auto-generated if None
            format: Output format ('txt', 'srt', 'json')

        Returns:
            Path to the saved file
        """
        if output_path is None:
            output_path = str(self.output_dir / f"transcription.{format}")

        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)

        try:
            if format == 'txt':
                self._save_as_txt(transcription, output_file)
            elif format == 'srt':
                self._save_as_srt(transcription, output_file)
            elif format == 'json':
                self._save_as_json(transcription, output_file)
            else:
                raise ValueError(f"Unsupported format: {format}")

            return str(output_file)
        except Exception as e:
            raise Exception(f"Failed to save transcription: {str(e)}")

    def _save_as_txt(self, transcription: dict, output_path: Path):
        """Save as plain text"""
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(transcription['text'])

    def _save_as_srt(self, transcription: dict, output_path: Path):
        """Save as SRT subtitle format"""
        with open(output_path, 'w', encoding='utf-8') as f:
            for i, segment in enumerate(transcription['segments'], start=1):
                start = self._format_timestamp(segment['start'])
                end = self._format_timestamp(segment['end'])
                text = segment['text'].strip()

                f.write(f"{i}\n")
                f.write(f"{start} --> {end}\n")
                f.write(f"{text}\n\n")

    def _save_as_json(self, transcription: dict, output_path: Path):
        """Save as JSON format"""
        import json
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(transcription, f, indent=2, ensure_ascii=False)

    @staticmethod
    def _format_timestamp(seconds: float) -> str:
        """Format seconds to SRT timestamp format (HH:MM:SS,mmm)"""
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
