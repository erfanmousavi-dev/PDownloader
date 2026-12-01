from textual.app import App
from textual.binding import Binding

from src.models.settings import Settings
from src.services.downloader import Downloader
from src.services.progress import ProgressManager
from src.ui.screens.main import MainScreen
from src.ui.styles import APP_CSS


class PDownloader(App):
    TITLE = "PDownloader"
    CSS = APP_CSS
    BINDINGS = [
        Binding("ctrl+q", "quit", "Quit", show=True, priority=True),
    ]

    def __init__(self):
        super().__init__()
        self.settings = Settings.load()
        self.progress = ProgressManager()
        self.downloader = Downloader(self.settings, self.progress)

    def on_mount(self) -> None:
        self.push_screen(MainScreen())
