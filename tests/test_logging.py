import json
import logging
import tempfile
import unittest
from pathlib import Path

from evoforge.logging_setup import configure_logging


class LoggingTests(unittest.TestCase):
    def tearDown(self):
        logger = logging.getLogger("evoforge")
        for handler in list(logger.handlers):
            if getattr(handler, "_evoforge_handler", False):
                logger.removeHandler(handler)
                handler.close()

    def test_json_lines_and_secret_redaction(self):
        with tempfile.TemporaryDirectory() as directory:
            logger = configure_logging("INFO", directory)
            logger.info("test event", extra={"fields": {"api_token": "do-not-leak"}})
            for handler in logger.handlers:
                handler.flush()
            record = json.loads((Path(directory) / "evoforge.jsonl").read_text(encoding="utf-8").strip())
            self.assertEqual(record["fields"]["api_token"], "[REDACTED]")

    def test_setup_is_idempotent_for_same_destination(self):
        with tempfile.TemporaryDirectory() as directory:
            logger = configure_logging("INFO", directory)
            first_count = len(logger.handlers)
            configure_logging("DEBUG", directory)
            self.assertEqual(len(logger.handlers), first_count)
            self.assertEqual(logger.level, logging.DEBUG)

    def test_destination_change_replaces_old_handler(self):
        with tempfile.TemporaryDirectory() as directory:
            first = Path(directory) / "one"
            second = Path(directory) / "two"
            configure_logging("INFO", first)
            logger = configure_logging("INFO", second)
            self.assertEqual(Path(logger.handlers[0].baseFilename).parent, second.resolve())


if __name__ == "__main__":
    unittest.main()
