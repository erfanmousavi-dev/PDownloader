import json
from dataclasses import asdict, dataclass, field, fields
from pathlib import Path

from src.paths import app_dir

SETTINGS_FILE = app_dir() / "settings.json"
DEFAULT_DOWNLOAD_DIR = app_dir() / "downloads"


@dataclass
class Settings:
    save_path: str = field(default_factory=lambda: str(DEFAULT_DOWNLOAD_DIR))
    proxy_enabled: bool = False
    proxy_type: str = "socks"
    proxy_ip: str = ""
    proxy_port: str = ""
    download_quality: str = "high"
    trust_all_certificates: bool = False
    browser_cookies_enabled: bool = False
    browser: str = "firefox"

    @classmethod
    def load(cls) -> "Settings":
        """Read settings from disk, falling back to the defaults."""
        settings = cls()

        if SETTINGS_FILE.exists():
            try:
                data = json.loads(SETTINGS_FILE.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                data = {}

            names = {item.name for item in fields(cls)}
            for name, value in data.items():
                if name in names:
                    setattr(settings, name, value)
        else:
            settings.save()

        if not settings.save_path:
            settings.save_path = str(DEFAULT_DOWNLOAD_DIR)

        try:
            Path(settings.save_path).expanduser().mkdir(
                parents=True,
                exist_ok=True,
            )
        except OSError:
            settings.save_path = str(DEFAULT_DOWNLOAD_DIR)
            DEFAULT_DOWNLOAD_DIR.mkdir(parents=True, exist_ok=True)

        return settings

    def save(self) -> None:
        SETTINGS_FILE.write_text(
            json.dumps(asdict(self), indent=4),
            encoding="utf-8",
        )
