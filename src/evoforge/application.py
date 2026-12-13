from __future__ import annotations

from dataclasses import dataclass
from enum import Enum

from evoforge.config import AppConfig


class ApplicationState(str, Enum):
    CREATED = "CREATED"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"


@dataclass
class Application:
    config: AppConfig
    state: ApplicationState = ApplicationState.CREATED

    def start(self) -> dict[str, str]:
        if self.state is ApplicationState.STOPPED:
            raise RuntimeError("A stopped application instance cannot be restarted.")
        self.state = ApplicationState.RUNNING
        return {
            "name": self.config.name,
            "environment": self.config.environment,
            "state": self.state.value,
            "model": "NOT_CONFIGURED",
            "network": "NOT_REQUIRED",
        }

    def stop(self) -> None:
        self.state = ApplicationState.STOPPED
