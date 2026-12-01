from pathlib import Path
from urllib.parse import urlparse

import yt_dlp

from src.models.download import Download
from src.models.settings import Settings
from src.services.progress import ProgressManager

QUALITY_FORMATS = {
    "low": "worst/worstvideo+worstaudio",
    "medium": "bestvideo[height<=720]+bestaudio/best[height<=720]",
    "high": "bestvideo+bestaudio/best",
}

PROXY_SCHEMES = {
    "http": "http",
    "socks": "socks5h",
}

YOUTUBE_HOSTS = {"youtube.com", "youtu.be"}


def is_youtube_url(url: str) -> bool:
    host = (urlparse(url).hostname or "").lower()
    return host in YOUTUBE_HOSTS or host.endswith(".youtube.com")


class YTDLPLogger:
    """Send yt-dlp messages to the app log instead of the terminal."""

    def __init__(self, progress: ProgressManager):
        self.progress = progress

    def debug(self, message: str) -> None:
        if not message.startswith("[debug]"):
            self.progress.log(message)

    def warning(self, message: str) -> None:
        self.progress.log(f"WARNING: {message}")

    def error(self, message: str) -> None:
        self.progress.log(f"ERROR: {message}")


class Downloader:
    def __init__(self, settings: Settings, progress: ProgressManager):
        self.settings = settings
        self.progress = progress

    def download(self, urls: list[str]) -> None:
        try:
            Path(self.settings.save_path).mkdir(parents=True, exist_ok=True)
        except OSError as error:
            self.progress.log(f"Cannot create download folder: {error}")
            return

        downloads = [self.progress.create(url) for url in urls]

        for download in downloads:
            url = download.url
            self.progress.log(f"Downloading: {url}")

            try:
                with yt_dlp.YoutubeDL(self.options(url, download)) as ydl:
                    result = ydl.download([url])
            except Exception as error:
                download.fail()
                self.progress.log(f"Failed: {url} ({error})")
                continue

            if result:
                download.fail()
                self.progress.log(f"Failed: {url}")
            else:
                download.status = "finished"
                download.progress = 100.0
                self.progress.log(f"Done: {url}")

    def options(self, url: str, download: Download) -> dict:
        options = {
            "outtmpl": str(Path(self.settings.save_path) / "%(title)s.%(ext)s"),
            "format": QUALITY_FORMATS.get(
                self.settings.download_quality,
                QUALITY_FORMATS["high"],
            ),
            "merge_output_format": "mp4",
            "nocheckcertificate": self.settings.trust_all_certificates,
            "ignoreerrors": True,
            "noprogress": True,
            "logger": YTDLPLogger(self.progress),
            "progress_hooks": [self.progress.hook(download)],
        }

        if (
            self.settings.proxy_enabled
            and self.settings.proxy_ip
            and self.settings.proxy_port
        ):
            scheme = PROXY_SCHEMES.get(self.settings.proxy_type, "socks5h")
            options["proxy"] = (
                f"{scheme}://{self.settings.proxy_ip}:{self.settings.proxy_port}"
            )

        if self.settings.browser_cookies_enabled:
            options["cookiesfrombrowser"] = (self.settings.browser,)

        if is_youtube_url(url):
            options["remote_components"] = ["ejs:github"]

        return options
