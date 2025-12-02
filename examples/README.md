# Examples

This directory contains example scripts and usage patterns for Transkript.

## Batch Transcription Script

`batch_transcribe.sh` - Process multiple TikTok videos in one go.

### Usage

1. Make the script executable:
```bash
chmod +x batch_transcribe.sh
```

2. Edit the script and add your TikTok URLs to the `urls` array

3. Run the script:
```bash
./batch_transcribe.sh
```

### Customization

Edit these variables in the script:
- `MODEL` - Whisper model size (tiny, base, small, medium, large)
- `FORMAT` - Output format (txt, srt, json)
- `OUTPUT_DIR` - Where to save transcriptions

## Python Script Example

You can also use Transkript as a Python library:

```python
from transkript.downloader import TikTokDownloader
from transkript.audio_extractor import AudioExtractor
from transkript.transcriber import Transcriber

# Download video
downloader = TikTokDownloader(output_dir="output")
video_path = downloader.download("https://www.tiktok.com/@user/video/123")

# Extract audio
extractor = AudioExtractor(output_dir="output")
audio_path = extractor.extract(video_path)

# Transcribe
transcriber = Transcriber(model_name="base", output_dir="output")
result = transcriber.transcribe(audio_path)

# Save transcription
transcriber.save_transcription(result, "transcription.txt", format="txt")

print(result['text'])
```
