from __future__ import annotations

import tomllib
from pathlib import Path

CONFIG_DIR = Path.home() / ".config" / "ynab-cli"
CONFIG_FILE = CONFIG_DIR / "config.toml"


def load() -> dict:
    if not CONFIG_FILE.exists():
        return {}
    return tomllib.loads(CONFIG_FILE.read_text())


def save(data: dict) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    lines = []
    for key, value in data.items():
        if isinstance(value, str):
            lines.append(f'{key} = "{value}"')
        else:
            lines.append(f"{key} = {value}")
    CONFIG_FILE.write_text("\n".join(lines) + "\n")


def get_default_plan_id() -> str | None:
    return load().get("default_plan_id")


def set_default_plan_id(plan_id: str) -> None:
    data = load()
    data["default_plan_id"] = plan_id
    save(data)
