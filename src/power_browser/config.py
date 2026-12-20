"""Environment-backed application settings."""

from dataclasses import dataclass
import os
import tempfile
from pathlib import Path


def _positive_int(name: str, default: int) -> int:
    raw = os.getenv(name)
    if raw is None:
        return default
    try:
        value = int(raw)
    except ValueError as exc:
        raise ValueError(f"{name} must be an integer") from exc
    if value < 1:
        raise ValueError(f"{name} must be at least 1")
    return value


@dataclass(frozen=True, slots=True)
class Settings:
    headless: bool = True
    timeout_ms: int = 30_000
    max_tabs: int = 5
    max_text_chars: int = 20_000
    screenshot_dir: Path = Path(tempfile.gettempdir()) / "power-browser"

    @classmethod
    def from_env(cls) -> "Settings":
        raw = os.getenv("POWER_BROWSER_HEADLESS", "true").lower()
        if raw not in {"true", "false", "1", "0", "yes", "no"}:
            raise ValueError("POWER_BROWSER_HEADLESS must be a boolean")
        return cls(
            headless=raw in {"true", "1", "yes"},
            timeout_ms=_positive_int("POWER_BROWSER_TIMEOUT_MS", 30_000),
            max_tabs=_positive_int("POWER_BROWSER_MAX_TABS", 5),
            max_text_chars=_positive_int("POWER_BROWSER_MAX_TEXT_CHARS", 20_000),
            screenshot_dir=Path(os.getenv("POWER_BROWSER_SCREENSHOT_DIR", str(
                Path(tempfile.gettempdir()) / "power-browser"
            ))).expanduser(),
        )
