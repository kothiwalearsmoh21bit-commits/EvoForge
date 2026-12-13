from __future__ import annotations

import json
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from evoforge.config import redact


class JsonLineFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        payload: dict[str, Any] = {
            "timestamp": datetime.fromtimestamp(record.created, timezone.utc).isoformat(),
            "level": record.levelname,
            "message": record.getMessage(),
        }
        if hasattr(record, "fields") and isinstance(record.fields, dict):
            payload["fields"] = redact(record.fields)
        return json.dumps(payload, ensure_ascii=False, sort_keys=True)


def configure_logging(level: str = "INFO", directory: str | Path = "logs") -> logging.Logger:
    """Configure one EvoForge file handler; repeated setup is idempotent."""
    normalized_level = level.upper()
    if normalized_level not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
        raise ValueError(f"Unsupported logging level: {level}")

    target_dir = Path(directory).expanduser().resolve()
    target_dir.mkdir(parents=True, exist_ok=True)
    target_file = (target_dir / "evoforge.jsonl").resolve()

    logger = logging.getLogger("evoforge")
    logger.setLevel(getattr(logging, normalized_level))
    logger.propagate = False

    for handler in list(logger.handlers):
        if getattr(handler, "_evoforge_handler", False):
            current = Path(handler.baseFilename).resolve()
            if current != target_file:
                logger.removeHandler(handler)
                handler.close()
            else:
                return logger

    handler = logging.FileHandler(target_file, encoding="utf-8")
    handler.setFormatter(JsonLineFormatter())
    handler._evoforge_handler = True  # type: ignore[attr-defined]
    logger.addHandler(handler)
    return logger
