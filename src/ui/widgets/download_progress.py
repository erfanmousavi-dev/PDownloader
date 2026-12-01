from textual.containers import Horizontal, Vertical
from textual.widgets import ProgressBar, Static

from src.models.download import Download


class DownloadProgress(Vertical):
    """One download row: title, status and a progress bar."""

    def __init__(self, download: Download):
        super().__init__()
        self.download = download
        self.ready = False

    def compose(self):
        with Horizontal(classes="download-row"):
            yield Static(self.download.title, classes="download-title")
            yield Static("Waiting...", classes="download-info")
        yield ProgressBar(total=100, show_percentage=False, show_eta=False)

    def on_mount(self) -> None:
        self.ready = True
        self.refresh_download()

    def refresh_download(self) -> None:
        if not self.ready:
            return

        download = self.download

        self.query_one(".download-title", Static).update(download.title)

        if download.status == "finished":
            info = "Done"
        elif download.status == "error":
            info = "Failed (check Logs)"
        elif download.status == "downloading":
            info = f"{download.progress:.1f}%"
            if download.speed:
                info += f"  |  {download.speed}"
            if download.eta:
                info += f"  |  ETA {download.eta}"
        else:
            info = "Waiting..."

        self.query_one(".download-info", Static).update(info)
        self.query_one(ProgressBar).update(
            progress=min(download.progress, 100.0)
        )
