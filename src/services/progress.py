from datetime import datetime
from threading import Lock

from src.models.download import Download


class ProgressManager:
    """Keeps the list of downloads and log lines.

    Downloads run in a worker thread, so the lists are guarded by a lock.
    The UI reads them with a timer; there are no callbacks to wire up.
    """

    def __init__(self):
        self._downloads: list[Download] = []
        self._logs: list[str] = []
        self._lock = Lock()

    def create(self, url: str) -> Download:
        download = Download(url)
        with self._lock:
            self._downloads.append(download)
        self.log(f"Added to queue: {url}")
        return download

    def hook(self, download: Download):
        """Return the callback yt-dlp calls with progress updates."""

        def callback(data: dict) -> None:
            download.update(data)

        return callback

    def log(self, message: str) -> None:
        line = f"[{datetime.now():%H:%M:%S}] {message}"
        with self._lock:
            self._logs.append(line)

    def logs(self) -> list[str]:
        with self._lock:
            return list(self._logs)

    def clear_logs(self) -> None:
        with self._lock:
            self._logs.clear()

    def downloads(self) -> list[Download]:
        with self._lock:
            return list(self._downloads)
