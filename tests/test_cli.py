import contextlib
import io
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from evoforge.cli import main


class CliTests(unittest.TestCase):
    def test_config_command_does_not_create_log_directory(self):
        with tempfile.TemporaryDirectory() as directory:
            previous = Path.cwd()
            try:
                os.chdir(directory)
                output = io.StringIO()
                with patch.dict(os.environ, {}, clear=True), contextlib.redirect_stdout(output):
                    result = main(["config"])
                self.assertEqual(result, 0)
                self.assertIn('"app.name": "EvoForge"', output.getvalue())
                self.assertFalse((Path(directory) / "logs").exists())
            finally:
                os.chdir(previous)

    def test_invalid_config_returns_stable_error_without_details(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "invalid.toml"
            path.write_text("[logging]\nlevel=42", encoding="utf-8")
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                result = main(["--config", str(path), "config"])
            self.assertEqual(result, 2)
            self.assertIn("CONFIG_INVALID", output.getvalue())
            self.assertNotIn(str(path), output.getvalue())


if __name__ == "__main__":
    unittest.main()
