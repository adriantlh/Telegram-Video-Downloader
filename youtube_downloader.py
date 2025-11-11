"""YouTube video downloader using yt-dlp."""
import os
import re
from pathlib import Path
from typing import Optional, Dict
import yt_dlp


class YouTubeDownloader:
    """Handle YouTube video downloads."""

    def __init__(self, download_path: str = "./downloads"):
        """Initialize the downloader."""
        self.download_path = Path(download_path)
        self.download_path.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def is_youtube_url(url: str) -> bool:
        """Check if the URL is a valid YouTube URL."""
        youtube_regex = (
            r"(https?://)?(www\.)?"
            r"(youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)"
            r"[\w-]+"
        )
        return bool(re.match(youtube_regex, url))

    async def download_video(
        self, url: str, max_file_size_mb: int = 50
    ) -> Optional[Dict[str, str]]:
        """
        Download a YouTube video.

        Args:
            url: YouTube video URL
            max_file_size_mb: Maximum file size in MB

        Returns:
            Dictionary with video info and file path, or None if failed
        """
        if not self.is_youtube_url(url):
            return None

        try:
            # Configure yt-dlp options
            ydl_opts = {
                "format": f"best[filesize<{max_file_size_mb}M]/best",
                "outtmpl": str(self.download_path / "%(id)s.%(ext)s"),
                "quiet": True,
                "no_warnings": True,
                "extract_flat": False,
            }

            # Download the video
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)

                if info is None:
                    return None

                # Get the downloaded file path
                video_id = info.get("id")
                ext = info.get("ext", "mp4")
                file_path = self.download_path / f"{video_id}.{ext}"

                return {
                    "file_path": str(file_path),
                    "title": info.get("title", "Unknown"),
                    "duration": info.get("duration", 0),
                    "ext": ext,
                    "video_id": video_id,
                }

        except Exception as e:
            print(f"Error downloading video: {e}")
            return None

    def cleanup_file(self, file_path: str) -> None:
        """Delete a downloaded file."""
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
        except Exception as e:
            print(f"Error cleaning up file: {e}")
