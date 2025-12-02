# Transkript - TikTok Reel Transcriber

A powerful and easy-to-use command-line application for downloading and transcribing TikTok videos using OpenAI's Whisper model.

## Features

- **Download TikTok Videos**: Automatically download videos from TikTok URLs
- **Audio Extraction**: Extract audio from video files
- **High-Quality Transcription**: Use OpenAI Whisper for accurate speech-to-text
- **Multiple Output Formats**: Save transcriptions as TXT, SRT (subtitles), or JSON
- **Language Support**: Auto-detect language or specify manually
- **Translation**: Translate non-English audio to English
- **Multiple Model Sizes**: Choose from 5 Whisper model sizes (tiny to large)
- **Clean Output**: Automatic cleanup of temporary files

## Requirements

- Python 3.8 or higher
- FFmpeg (for audio processing)

### Installing FFmpeg

**Ubuntu/Debian:**
```bash
sudo apt update && sudo apt install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Windows:**
Download from [ffmpeg.org](https://ffmpeg.org/download.html) and add to PATH.

## Installation

1. Clone the repository:
```bash
git clone https://github.com/HamzaELHANBALI/transkript.git
cd transkript
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install the package:
```bash
pip install -e .
```

Or install dependencies directly:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Transcription

Transcribe a TikTok video with default settings:
```bash
transkript transcribe https://www.tiktok.com/@user/video/1234567890
```

### Advanced Options

**Specify Whisper model size:**
```bash
transkript transcribe <URL> --model small
```

**Choose output format:**
```bash
transkript transcribe <URL> --format srt  # For subtitles
transkript transcribe <URL> --format json  # For detailed output
```

**Custom output filename:**
```bash
transkript transcribe <URL> --output my_transcription
```

**Specify language:**
```bash
transkript transcribe <URL> --language es  # Spanish
```

**Translate to English:**
```bash
transkript transcribe <URL> --translate
```

**Keep downloaded files:**
```bash
transkript transcribe <URL> --keep-files
```

**Custom output directory:**
```bash
transkript transcribe <URL> --output-dir my_transcriptions
```

### Get Video Information

View video metadata without downloading:
```bash
transkript info https://www.tiktok.com/@user/video/1234567890
```

### List Available Models

See all available Whisper models and their characteristics:
```bash
transkript models
```

## Command Reference

### `transcribe`

Transcribe a TikTok video from URL.

**Arguments:**
- `URL` - TikTok video URL (required)

**Options:**
- `-m, --model` - Whisper model size: tiny, base, small, medium, large (default: base)
- `-l, --language` - Language code (e.g., en, es, fr). Auto-detected if not specified
- `-f, --format` - Output format: txt, srt, json (default: txt)
- `-o, --output` - Custom output filename (without extension)
- `--keep-files` - Keep downloaded video and audio files
- `--output-dir` - Output directory for all files (default: output)
- `--translate` - Translate to English instead of transcribing

### `info`

Get information about a TikTok video without downloading.

**Arguments:**
- `URL` - TikTok video URL (required)

### `models`

List available Whisper models and their characteristics.

## Whisper Model Comparison

| Model  | Size    | Speed      | Description                |
|--------|---------|------------|----------------------------|
| tiny   | 39 MB   | ~32x faster| Least accurate             |
| base   | 74 MB   | ~16x faster| Good for quick transcription|
| small  | 244 MB  | ~6x faster | Balanced speed/accuracy    |
| medium | 769 MB  | ~2x faster | High accuracy              |
| large  | 1550 MB | 1x baseline| Best accuracy              |

**Recommendation:** Use `base` for quick results or `small` for better accuracy.

## Examples

### Example 1: Quick Transcription
```bash
transkript transcribe https://www.tiktok.com/@chef/video/7123456789
```

### Example 2: High-Quality Subtitle Generation
```bash
transkript transcribe https://www.tiktok.com/@musician/video/7234567890 \
  --model small \
  --format srt \
  --output music_video
```

### Example 3: Translate Foreign Language Video
```bash
transkript transcribe https://www.tiktok.com/@spanish/video/7345678901 \
  --translate \
  --model medium
```

### Example 4: Batch Processing (Bash)
```bash
#!/bin/bash
urls=(
  "https://www.tiktok.com/@user1/video/1111111111"
  "https://www.tiktok.com/@user2/video/2222222222"
  "https://www.tiktok.com/@user3/video/3333333333"
)

for url in "${urls[@]}"; do
  transkript transcribe "$url" --model base --format txt
done
```

## Output Files

By default, files are saved to the `output/` directory:
- **Video files**: `output/<video_id>.mp4` (removed unless `--keep-files`)
- **Audio files**: `output/<video_id>.mp3` (removed unless `--keep-files`)
- **Transcriptions**: `output/<video_id>.<format>` (kept permanently)

## Troubleshooting

### FFmpeg Not Found
If you get an error about FFmpeg:
1. Install FFmpeg using instructions above
2. Ensure it's in your system PATH
3. Restart your terminal

### CUDA/GPU Support
Whisper can use GPU acceleration if available:
- Install PyTorch with CUDA support: [pytorch.org](https://pytorch.org)
- The application will automatically use GPU if detected

### Model Download
First-time use of each model downloads it from OpenAI:
- Models are cached in `~/.cache/whisper/`
- Requires internet connection on first use

### TikTok URL Issues
If download fails:
- Ensure the URL is public and accessible
- Try updating yt-dlp: `pip install --upgrade yt-dlp`
- Some regions may have restrictions

## Development

### Project Structure
```
transkript/
├── src/
│   └── transkript/
│       ├── __init__.py
│       ├── main.py           # CLI interface
│       ├── downloader.py     # TikTok video downloader
│       ├── audio_extractor.py # Audio extraction
│       ├── transcriber.py    # Whisper transcription
│       └── utils.py          # Utility functions
├── requirements.txt
├── pyproject.toml
└── README.md
```

### Running Tests
```bash
pytest
```

### Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## License

MIT License - feel free to use this project for any purpose.

## Credits

- [OpenAI Whisper](https://github.com/openai/whisper) - Speech recognition model
- [yt-dlp](https://github.com/yt-dlp/yt-dlp) - Video downloader
- [MoviePy](https://github.com/Zulko/moviepy) - Video editing library

## Support

For issues, questions, or suggestions:
- Open an issue on GitHub
- Check existing issues for solutions

---

Made with ❤️ for the transcription community
