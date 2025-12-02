"""Utility functions for the transcriber application"""

import os
from pathlib import Path
from typing import Optional
import colorama
from colorama import Fore, Style

colorama.init(autoreset=True)


def print_success(message: str):
    """Print success message in green"""
    print(f"{Fore.GREEN}✓ {message}{Style.RESET_ALL}")


def print_error(message: str):
    """Print error message in red"""
    print(f"{Fore.RED}✗ {message}{Style.RESET_ALL}")


def print_info(message: str):
    """Print info message in blue"""
    print(f"{Fore.BLUE}ℹ {message}{Style.RESET_ALL}")


def print_warning(message: str):
    """Print warning message in yellow"""
    print(f"{Fore.YELLOW}⚠ {message}{Style.RESET_ALL}")


def format_duration(seconds: float) -> str:
    """Format duration in seconds to human-readable format

    Args:
        seconds: Duration in seconds

    Returns:
        Formatted string (e.g., "1m 30s")
    """
    if seconds < 60:
        return f"{int(seconds)}s"

    minutes = int(seconds // 60)
    secs = int(seconds % 60)

    if minutes < 60:
        return f"{minutes}m {secs}s"

    hours = minutes // 60
    minutes = minutes % 60
    return f"{hours}h {minutes}m {secs}s"


def validate_url(url: str) -> bool:
    """Validate if the URL is a TikTok URL

    Args:
        url: URL to validate

    Returns:
        True if valid TikTok URL, False otherwise
    """
    tiktok_domains = ['tiktok.com', 'vm.tiktok.com', 'vt.tiktok.com']
    return any(domain in url.lower() for domain in tiktok_domains)


def cleanup_file(file_path: str, keep: bool = False):
    """Clean up temporary files

    Args:
        file_path: Path to the file to delete
        keep: If True, keep the file instead of deleting
    """
    if keep or not file_path:
        return

    try:
        path = Path(file_path)
        if path.exists() and path.is_file():
            path.unlink()
    except Exception:
        pass


def ensure_directory(directory: str) -> Path:
    """Ensure a directory exists, create if not

    Args:
        directory: Directory path

    Returns:
        Path object of the directory
    """
    path = Path(directory)
    path.mkdir(parents=True, exist_ok=True)
    return path


def get_output_filename(
    base_name: str,
    output_dir: str,
    extension: str,
    custom_name: Optional[str] = None
) -> str:
    """Generate output filename

    Args:
        base_name: Base name for the file
        output_dir: Output directory
        extension: File extension (without dot)
        custom_name: Optional custom filename

    Returns:
        Full path to the output file
    """
    if custom_name:
        filename = f"{custom_name}.{extension}"
    else:
        filename = f"{base_name}.{extension}"

    return str(Path(output_dir) / filename)
