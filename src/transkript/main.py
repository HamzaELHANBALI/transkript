"""Main CLI interface for TikTok Reel Transcriber"""

import click
import sys
from pathlib import Path
from typing import Optional

from .downloader import TikTokDownloader
from .audio_extractor import AudioExtractor
from .transcriber import Transcriber
from .utils import (
    print_success,
    print_error,
    print_info,
    print_warning,
    validate_url,
    cleanup_file,
    ensure_directory,
    get_output_filename,
    format_duration
)


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """TikTok Reel Transcriber - Download and transcribe TikTok videos"""
    pass


@cli.command()
@click.argument('url')
@click.option(
    '--model',
    '-m',
    type=click.Choice(['tiny', 'base', 'small', 'medium', 'large']),
    default='base',
    help='Whisper model size (default: base)'
)
@click.option(
    '--language',
    '-l',
    help='Language code (e.g., en, es, fr). Auto-detected if not specified'
)
@click.option(
    '--format',
    '-f',
    type=click.Choice(['txt', 'srt', 'json']),
    default='txt',
    help='Output format (default: txt)'
)
@click.option(
    '--output',
    '-o',
    help='Custom output filename (without extension)'
)
@click.option(
    '--keep-files',
    is_flag=True,
    help='Keep downloaded video and audio files'
)
@click.option(
    '--output-dir',
    default='output',
    help='Output directory for all files (default: output)'
)
@click.option(
    '--translate',
    is_flag=True,
    help='Translate to English instead of transcribing'
)
def transcribe(
    url: str,
    model: str,
    language: Optional[str],
    format: str,
    output: Optional[str],
    keep_files: bool,
    output_dir: str,
    translate: bool
):
    """Transcribe a TikTok video from URL

    Example:
        transkript transcribe https://www.tiktok.com/@user/video/1234567890
    """
    try:
        # Validate URL
        if not validate_url(url):
            print_error("Invalid TikTok URL. Please provide a valid TikTok video URL.")
            sys.exit(1)

        # Ensure output directory exists
        ensure_directory(output_dir)

        print_info(f"Starting transcription process...")
        print_info(f"URL: {url}")
        print_info(f"Model: {model}")
        print_info(f"Output format: {format}")

        # Step 1: Download video
        print_info("Downloading TikTok video...")
        downloader = TikTokDownloader(output_dir=output_dir)

        try:
            video_info = downloader.get_video_info(url)
            print_info(f"Title: {video_info.get('title', 'Unknown')}")
            print_info(f"Uploader: {video_info.get('uploader', 'Unknown')}")
        except Exception:
            print_warning("Could not extract video info, continuing with download...")

        video_path = downloader.download(url, filename=output)
        print_success(f"Video downloaded: {video_path}")

        # Step 2: Extract audio
        print_info("Extracting audio from video...")
        audio_extractor = AudioExtractor(output_dir=output_dir)
        audio_path = audio_extractor.extract(video_path)
        print_success(f"Audio extracted: {audio_path}")

        # Step 3: Transcribe audio
        print_info(f"Loading Whisper model '{model}' (this may take a moment)...")
        transcriber = Transcriber(
            model_name=model,
            output_dir=output_dir
        )

        task = 'translate' if translate else 'transcribe'
        action = "Translating" if translate else "Transcribing"
        print_info(f"{action} audio...")

        result = transcriber.transcribe(
            audio_path,
            language=language,
            task=task
        )

        detected_lang = result.get('language', 'unknown')
        print_success(f"Audio transcribed successfully (detected language: {detected_lang})")

        # Step 4: Save transcription
        if output:
            transcription_path = get_output_filename(
                output, output_dir, format, output
            )
        else:
            base_name = Path(video_path).stem
            transcription_path = get_output_filename(
                base_name, output_dir, format
            )

        saved_path = transcriber.save_transcription(
            result,
            output_path=transcription_path,
            format=format
        )
        print_success(f"Transcription saved: {saved_path}")

        # Step 5: Cleanup temporary files
        if not keep_files:
            print_info("Cleaning up temporary files...")
            cleanup_file(video_path)
            cleanup_file(audio_path)
            print_success("Temporary files removed")

        # Display transcription preview
        text = result['text']
        print_info("\n" + "=" * 60)
        print_info("TRANSCRIPTION PREVIEW:")
        print_info("=" * 60)
        preview_length = 500
        if len(text) > preview_length:
            print(text[:preview_length] + "...")
        else:
            print(text)
        print_info("=" * 60 + "\n")

        print_success("✅ Transcription complete!")

    except KeyboardInterrupt:
        print_warning("\nProcess interrupted by user")
        sys.exit(1)
    except Exception as e:
        print_error(f"Error: {str(e)}")
        sys.exit(1)


@cli.command()
@click.argument('url')
def info(url: str):
    """Get information about a TikTok video without downloading

    Example:
        transkript info https://www.tiktok.com/@user/video/1234567890
    """
    try:
        if not validate_url(url):
            print_error("Invalid TikTok URL. Please provide a valid TikTok video URL.")
            sys.exit(1)

        print_info("Fetching video information...")
        downloader = TikTokDownloader()
        info = downloader.get_video_info(url)

        print_success("\n" + "=" * 60)
        print_success("VIDEO INFORMATION:")
        print_success("=" * 60)
        print(f"Title: {info.get('title', 'Unknown')}")
        print(f"Uploader: {info.get('uploader', 'Unknown')}")
        duration = info.get('duration', 0)
        print(f"Duration: {format_duration(duration)}")
        print(f"Description: {info.get('description', 'No description')[:200]}")
        print_success("=" * 60 + "\n")

    except Exception as e:
        print_error(f"Error: {str(e)}")
        sys.exit(1)


@cli.command()
def models():
    """List available Whisper models and their characteristics"""
    models_info = [
        ("tiny", "39 MB", "~32x faster", "Least accurate"),
        ("base", "74 MB", "~16x faster", "Good for quick transcription"),
        ("small", "244 MB", "~6x faster", "Balanced speed/accuracy"),
        ("medium", "769 MB", "~2x faster", "High accuracy"),
        ("large", "1550 MB", "1x (baseline)", "Best accuracy"),
    ]

    print_info("\n" + "=" * 70)
    print_info("AVAILABLE WHISPER MODELS:")
    print_info("=" * 70)
    print(f"{'Model':<10} {'Size':<12} {'Speed':<15} {'Description':<25}")
    print("-" * 70)

    for model, size, speed, desc in models_info:
        print(f"{model:<10} {size:<12} {speed:<15} {desc:<25}")

    print_info("=" * 70)
    print_info("\nRecommendation: Use 'base' for quick results or 'small' for better accuracy")
    print()


if __name__ == '__main__':
    cli()
