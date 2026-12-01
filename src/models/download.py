from dataclasses import dataclass
from pathlib import Path


@dataclass
class Download:
    url: str
    title: str = ""
    status: str = "waiting"
    progress: float = 0.0
    speed: str = ""
    eta: str = ""

    def __post_init__(self):
        if not self.title:
            self.title = self.url

    def update(self, data: dict) -> None:
        """Apply one progress event from yt-dlp."""
        status = data.get("status")

        if status == "downloading":
            self.status = "downloading"
            self.speed = data.get("_speed_str", "")
            self.eta = data.get("_eta_str", "")

            total = data.get("total_bytes") or data.get("total_bytes_estimate")
            if total:
                downloaded = data.get("downloaded_bytes", 0)
                self.progress = downloaded / total * 100

        elif status == "finished":
            self.status = "finished"
            self.progress = 100.0
            self.speed = ""
            self.eta = ""

        elif status == "error":
            self.status = "error"
            self.speed = ""
            self.eta = ""

        filename = data.get("filename")
        info = data.get("info_dict") or {}
        title = info.get("title")

        if title:
            self.title = title
        elif filename:
            self.title = Path(filename).name

    def fail(self) -> None:
        self.status = "error"
        self.speed = ""
        self.eta = ""
