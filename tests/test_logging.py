import json
import logging
import tempfile
import unittest
from contextlib import contextmanager
from pathlib import Path

from evoforge.logging_setup import configure_logging


@contextmanager
def managed_logger(level, directory):
    logger = configure_logging(level, directory)
    try:
        yield logger
    finally:
        for handler in list(logger.handlers):
            if getattr(handler, "_evoforge_handler", False):
                logger.removeHandler(handler)
                handler.flush()
                handler.close()


class LoggingTests(unittest.TestCase):
    def test_json_lines_and_secret_redaction(self):
        with tempfile.TemporaryDirectory() as directory, managed_logger("INFO", directory) as logger:
            logger.info("test event", extra={"fields": {"api_token": "do-not-leak"}})
            for handler in logger.handlers:
                handler.flush()
            record = json.loads(
                (Path(directory) / "evoforge.jsonl").read_text(encoding="utf-8").strip()
            )
            self.assertEqual(record["fields"]["api_token"], "[REDACTED]")

    def test_setup_is_idempotent_for_same_destination(self):
        with tempfile.TemporaryDirectory() as directory, managed_logger("INFO", directory) as logger:
            first_count = len(logger.handlers)
            configure_logging("DEBUG", directory)
            self.assertEqual(len(logger.handlers), first_count)
            self.assertEqual(logger.level, logging.DEBUG)

    def test_destination_change_replaces_old_handler(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "one"
            second = Path(directory) / "two"
            with managed_logger("INFO", first):
                with managed_logger("INFO", second) as logger:
                    self.assertEqual(
                        Path(logger.handlers[0].baseFilename).parent, second.resolve()
                    )


if __name__ == "__main__":
    unittest.main()
