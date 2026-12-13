"""Stable application error taxonomy."""

class EvoForgeError(Exception):
    code = "EVOFORGE_ERROR"


class ConfigNotFoundError(EvoForgeError):
    code = "CONFIG_NOT_FOUND"


class ConfigInvalidError(EvoForgeError):
    code = "CONFIG_INVALID"


class ModelUnavailableError(EvoForgeError):
    code = "MODEL_UNAVAILABLE"
