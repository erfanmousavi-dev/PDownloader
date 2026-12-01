from pathlib import Path

from textual.app import ComposeResult
from textual.containers import Horizontal, Vertical, VerticalScroll
from textual.screen import ModalScreen
from textual.widgets import Button, Checkbox, Input, Label, Select, Static

from src.models.settings import Settings

QUALITY_OPTIONS = [
    ("Low", "low"),
    ("Medium (720p)", "medium"),
    ("High (best)", "high"),
]

PROXY_OPTIONS = [
    ("HTTP", "http"),
    ("SOCKS5", "socks"),
]

BROWSER_OPTIONS = [
    ("Firefox", "firefox"),
    ("Chrome", "chrome"),
]

# widget id -> Settings attribute
FIELDS = {
    "save-path": "save_path",
    "quality": "download_quality",
    "proxy-enabled": "proxy_enabled",
    "proxy-type": "proxy_type",
    "proxy-ip": "proxy_ip",
    "proxy-port": "proxy_port",
    "trust-certificates": "trust_all_certificates",
    "cookies-enabled": "browser_cookies_enabled",
    "browser": "browser",
}


def select_value(options: list[tuple[str, str]], value: str) -> str:
    """Use `value` if the Select knows it, otherwise the first option."""
    allowed = [option_value for _, option_value in options]
    return value if value in allowed else allowed[0]


def field(label: str, widget) -> ComposeResult:
    """A compact one-line settings row: label on the left, field on the right."""
    with Horizontal(classes="field"):
        yield Label(label, classes="field-label")
        yield widget


class OptionsScreen(ModalScreen):
    BINDINGS = [("escape", "cancel", "Cancel")]

    def __init__(self, settings: Settings):
        super().__init__()
        self.settings = settings

    def compose(self) -> ComposeResult:
        with Vertical(id="options-dialog"):
            yield Static("Options", classes="modal-title")

            with VerticalScroll(id="options-body"):
                yield from field(
                    "Save folder",
                    Input(
                        value=self.settings.save_path,
                        id="save-path",
                        compact=True,
                    ),
                )
                yield from field(
                    "Quality",
                    Select(
                        QUALITY_OPTIONS,
                        value=select_value(
                            QUALITY_OPTIONS,
                            self.settings.download_quality,
                        ),
                        id="quality",
                        allow_blank=False,
                        compact=True,
                    ),
                )

                yield Static("Proxy", classes="section-title")
                yield Checkbox(
                    "Use a proxy",
                    value=self.settings.proxy_enabled,
                    id="proxy-enabled",
                    compact=True,
                )
                yield from field(
                    "Type",
                    Select(
                        PROXY_OPTIONS,
                        value=select_value(
                            PROXY_OPTIONS,
                            self.settings.proxy_type,
                        ),
                        id="proxy-type",
                        allow_blank=False,
                        compact=True,
                    ),
                )
                yield from field(
                    "Host",
                    Input(
                        value=self.settings.proxy_ip,
                        placeholder="127.0.0.1",
                        id="proxy-ip",
                        compact=True,
                    ),
                )
                yield from field(
                    "Port",
                    Input(
                        value=self.settings.proxy_port,
                        placeholder="8080",
                        id="proxy-port",
                        compact=True,
                    ),
                )

                yield Static("Security", classes="section-title")
                yield Checkbox(
                    "Trust all certificates",
                    value=self.settings.trust_all_certificates,
                    id="trust-certificates",
                    compact=True,
                )

                yield Static("Cookies", classes="section-title")
                yield Checkbox(
                    "Use cookies from my browser",
                    value=self.settings.browser_cookies_enabled,
                    id="cookies-enabled",
                    compact=True,
                )
                yield from field(
                    "Browser",
                    Select(
                        BROWSER_OPTIONS,
                        value=select_value(
                            BROWSER_OPTIONS,
                            self.settings.browser,
                        ),
                        id="browser",
                        allow_blank=False,
                        compact=True,
                    ),
                )

            with Horizontal(classes="modal-actions"):
                yield Button("Save", id="save", variant="primary")
                yield Button("Cancel", id="cancel")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "save":
            self.save()
        elif event.button.id == "cancel":
            self.dismiss()

    def action_cancel(self) -> None:
        self.dismiss()

    def save(self) -> None:
        save_path = self.query_one("#save-path", Input).value.strip()

        if not save_path:
            self.notify("Please choose a download folder", severity="error")
            return

        try:
            Path(save_path).expanduser().mkdir(parents=True, exist_ok=True)
        except OSError as error:
            self.notify(f"Cannot use that folder: {error}", severity="error")
            return

        for widget_id, attribute in FIELDS.items():
            setattr(
                self.settings,
                attribute,
                self.query_one(f"#{widget_id}").value,
            )

        self.settings.save_path = str(Path(save_path).expanduser())

        try:
            self.settings.save()
        except OSError as error:
            self.notify(f"Could not save settings: {error}", severity="error")
            return

        self.app.notify("Settings saved")
        self.app.progress.log("Settings saved")
        self.dismiss()
