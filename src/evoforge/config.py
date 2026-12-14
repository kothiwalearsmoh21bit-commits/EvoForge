from __future__ import annotations

import os
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from evoforge.errors import ConfigInvalidError, ConfigNotFoundError

_SECRET_FRAGMENTS = (
    "password", "passwd", "secret", "token", "api_key",
    "access_key", "private_key", "credential",
)
_ALLOWED_TOP_LEVEL = {"app", "logging"}
_ALLOWED_KEYS = {
    "app": {"name", "environment"},
    "logging": {"level", "directory"},
}


@dataclass(frozen=True)
class AppConfig:
    name: str = "EvoForge"
    environment: str = "development"
    log_level: str = "INFO"
    log_directory: str = "logs"

    def as_dict(self) -> dict[str, str]:
        return {
            "app.name": self.name,
            "app.environment": self.environment,
            "logging.level": self.log_level,
            "logging.directory": self.log_directory,
        }


def _secret_key(key: str) -> bool:
    normalized = key.lower().replace("-", "_")
    return any(fragment in normalized for fragment in _SECRET_FRAGMENTS)


def redact(value: Any, key: str = "") -> Any:
    """Recursively redact likely secret-bearing structured fields.

    This is a best-effort structured-data filter, not a DLP system.
    """
    if _secret_key(key):
        return "[REDACTED]"
    if isinstance(value, dict):
        return {str(k): redact(v, str(k)) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(item) for item in value]
    return value


def _validate_keys(raw: dict[str, Any]) -> None:
    unknown_sections = set(raw) - _ALLOWED_TOP_LEVEL
    if unknown_sections:
        names = ", ".join(sorted(str(item) for item in unknown_sections))
        raise ConfigInvalidError(f"Unknown configuration section(s): {names}.")
    for section, allowed in _ALLOWED_KEYS.items():
        values = raw.get(section, {})
        if not isinstance(values, dict):
            raise ConfigInvalidError(f"The [{section}] section must be a table.")
        unknown = set(values) - allowed
        if unknown:
            names = ", ".join(sorted(str(item) for item in unknown))
            raise ConfigInvalidError(f"Unknown key(s) in [{section}]: {names}.")


def load_config(path: str | Path | None = None, environ: dict[str, str] | None = None) -> AppConfig:
    env = os.environ if environ is None else environ
    raw: dict[str, Any] = {}

    if path is not None:
        config_path = Path(path).expanduser()
        if not config_path.is_file():
            raise ConfigNotFoundError(f"Configuration file not found: {config_path}")
        try:
            with config_path.open("rb") as stream:
                raw = tomllib.load(stream)
        except (tomllib.TOMLDecodeError, OSError) as exc:
            raise ConfigInvalidError("Unable to parse configuration file.") from exc

    _validate_keys(raw)
    app = raw.get("app", {})
    logging = raw.get("logging", {})

    values = {
        "name": app.get("name", "EvoForge"),
        "environment": app.get("environment", "development"),
        "log_level": logging.get("level", "INFO"),
        "log_directory": logging.get("directory", "logs"),
    }
    env_map = {
        "EVOFORGE_APP_NAME": "name",
        "EVOFORGE_APP_ENVIRONMENT": "environment",
        "EVOFORGE_LOG_LEVEL": "log_level",
        "EVOFORGE_LOG_DIR": "log_directory",
    }
    for env_key, field in env_map.items():
        if env_key in env:
            values[field] = env[env_key]

    if not all(isinstance(v, str) and v.strip() for v in values.values()):
        raise ConfigInvalidError("Configuration values must be non-empty strings.")
    if values["log_level"].upper() not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ConfigInvalidError("logging.level must be DEBUG, INFO, WARNING, ERROR, or CRITICAL.")

    return AppConfig(
        name=values["name"].strip(),
        environment=values["environment"].strip(),
        log_level=values["log_level"].upper(),
        log_directory=values["log_directory"].strip(),
    )
