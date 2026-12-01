from datetime import datetime

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical
from textual.screen import ModalScreen
from textual.widgets import Button, RichLog, Static

from src.paths import logs_dir


class LogsScreen(ModalScreen):
    BINDINGS = [("escape", "close", "Close")]

    def __init__(self):
        super().__init__()
        self.shown_lines = 0

    def compose(self) -> ComposeResult:
        with Vertical(id="logs-dialog"):
            yield Static("Logs", classes="modal-title")
            yield RichLog(id="log-view", wrap=True, markup=False)

            with Horizontal(classes="modal-actions"):
                yield Button("Save to file", id="save")
                yield Button("Clear", id="clear")
                yield Button("Close", id="close", variant="primary")

    def on_mount(self) -> None:
        self.write_new_logs()
        self.set_interval(0.25, self.write_new_logs)

    def write_new_logs(self) -> None:
        lines = self.app.progress.logs()
        log_view = self.query_one("#log-view", RichLog)

        for line in lines[self.shown_lines:]:
            log_view.write(line)

        self.shown_lines = len(lines)

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "close":
            self.dismiss()
        elif event.button.id == "save":
            self.save_logs()
        elif event.button.id == "clear":
            self.clear_logs()

    def action_close(self) -> None:
        self.dismiss()

    def save_logs(self) -> None:
        lines = self.app.progress.logs()

        if not lines:
            self.notify("No logs to save", severity="warning")
            return

        path = logs_dir() / (
            f"pdownloader_{datetime.now():%Y-%m-%d_%H-%M-%S}.txt"
        )

        try:
            path.write_text("\n".join(lines), encoding="utf-8")
        except OSError as error:
            self.notify(f"Could not save logs: {error}", severity="error")
            return

        self.notify(f"Saved {path.name}")

    def clear_logs(self) -> None:
        self.app.progress.clear_logs()
        self.query_one("#log-view", RichLog).clear()
        self.shown_lines = 0
