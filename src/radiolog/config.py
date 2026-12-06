"""Runtime configuration, read from the environment only.

Nothing host-specific lives in the repo: the serial port, the state directory and the LLM endpoint
all come from the environment, so the same code runs on the Windows bench host and later on the Pi5.
A missing required setting fails loudly at startup instead of falling back to a guess.
"""

from __future__ import annotations

import os
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path

DEFAULT_LLM_URL = "http://localhost:1234/v1"


class ConfigError(RuntimeError):
    """A required setting is missing or invalid."""


@dataclass(frozen=True)
class Config:
    serial_port: str
    state_dir: Path
    llm_url: str

    @property
    def db_path(self) -> Path:
        return self.state_dir / "radiolog.db"


def load(env: Mapping[str, str] | None = None) -> Config:
    """Build the configuration from ``env`` (defaults to ``os.environ``)."""
    env = os.environ if env is None else env

    port = env.get("RADIOLOG_SERIAL_PORT", "").strip()
    if not port:
        raise ConfigError(
            "RADIOLOG_SERIAL_PORT is not set: name the companion radio's serial port "
            "(for example COM13 on Windows or /dev/ttyACM0 on Linux)"
        )

    state = env.get("RADIOLOG_STATE_DIR", "").strip()
    state_dir = Path(state).expanduser() if state else Path.home() / ".radiolog"

    llm_url = env.get("RADIOLOG_LLM_URL", "").strip() or DEFAULT_LLM_URL

    return Config(serial_port=port, state_dir=state_dir, llm_url=llm_url)
