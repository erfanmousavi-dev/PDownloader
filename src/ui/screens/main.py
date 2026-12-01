from textual import work
from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import Screen
from textual.widgets import (
    Button,
    Footer,
    Header,
    Input,
    Label,
    ListItem,
    ListView,
    Static,
)

from src.ui.screens.logs import LogsScreen
from src.ui.screens.options import OptionsScreen
from src.ui.widgets.download_progress import DownloadProgress


class MainScreen(Screen):
    BINDINGS = [
        ("ctrl+s", "download", "Download"),
        ("ctrl+r", "remove_link", "Remove"),
        ("ctrl+o", "options", "Options"),
        ("ctrl+l", "logs", "Logs"),
    ]

    def __init__(self):
        super().__init__()
        self.links: list[str] = []
        self.shown_downloads = 0

    def compose(self) -> ComposeResult:
        yield Header()

        with Vertical(id="main"):
            yield Static(
                "Paste a link and press Enter. You can add as many as you like.",
                id="intro",
            )
            yield Input(placeholder="https://...", id="link-input")

            yield Static("Queue (0)", id="queue-title")
            yield ListView(id="link-list")

            with Horizontal(id="actions"):
                yield Button("Download", id="download", variant="primary")
                yield Button("Remove", id="remove")
                yield Button("Clear", id="clear")

            yield Static("Downloads", id="downloads-title")
            with VerticalScroll(id="downloads"):
                yield Static("Nothing downloaded yet.", id="downloads-empty")

        yield Footer()

    def on_mount(self) -> None:
        self.set_interval(0.25, self.refresh_downloads)

    # -- Links -------------------------------------------------------------

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self.add_links(event.value)
        event.input.value = ""

    def add_links(self, text: str) -> None:
        if not text.strip():
            return

        new_links = []
        for link in text.replace(",", " ").split():
            if link not in self.links and link not in new_links:
                new_links.append(link)

        if not new_links:
            self.notify("Those links are already in the queue", severity="warning")
            return

        self.links.extend(new_links)
        self.refresh_queue()
        self.app.progress.log(f"Added {len(new_links)} link(s)")
        self.notify(f"Added {len(new_links)} link(s)")

    def refresh_queue(self) -> None:
        self.query_one("#queue-title", Static).update(
            f"Queue ({len(self.links)})"
        )

        link_list = self.query_one("#link-list", ListView)
        link_list.clear()

        for index, link in enumerate(self.links, start=1):
            link_list.append(ListItem(Label(f"{index}. {link}")))

    def action_remove_link(self) -> None:
        link_list = self.query_one("#link-list", ListView)

        if link_list.index is None:
            self.notify("Select a link first", severity="warning")
            return

        removed = self.links.pop(link_list.index)
        self.refresh_queue()
        self.app.progress.log(f"Removed link: {removed}")
        self.notify(f"Removed: {removed}")

    def action_clear(self) -> None:
        if not self.links:
            return

        self.links.clear()
        self.refresh_queue()
        self.app.progress.log("Queue cleared")
        self.notify("Queue cleared")

    # -- Downloads ---------------------------------------------------------

    def action_download(self) -> None:
        if not self.links:
            self.notify("Add a link first", severity="warning")
            return

        links = list(self.links)
        self.links.clear()
        self.refresh_queue()
        self.app.progress.log(f"Download requested for {len(links)} link(s)")
        self.download_links(links)
        self.notify(f"Downloading {len(links)} link(s)")

    @work(thread=True)
    def download_links(self, links: list[str]) -> None:
        self.app.downloader.download(links)

    def refresh_downloads(self) -> None:
        downloads = self.app.progress.downloads()
        container = self.query_one("#downloads", VerticalScroll)

        new_downloads = downloads[self.shown_downloads:]
        if new_downloads:
            self.shown_downloads = len(downloads)

            for placeholder in container.query("#downloads-empty"):
                placeholder.remove()

            container.mount(
                *(DownloadProgress(download) for download in new_downloads)
            )

        for widget in container.query(DownloadProgress):
            widget.refresh_download()

    # -- Navigation --------------------------------------------------------

    def action_options(self) -> None:
        self.app.push_screen(OptionsScreen(self.app.settings))

    def action_logs(self) -> None:
        self.app.push_screen(LogsScreen())

    def on_button_pressed(self, event: Button.Pressed) -> None:
        actions = {
            "download": self.action_download,
            "remove": self.action_remove_link,
            "clear": self.action_clear,
        }
        action = actions.get(event.button.id)
        if action:
            action()
