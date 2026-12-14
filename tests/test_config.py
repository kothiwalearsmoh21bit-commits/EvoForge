import tempfile
import unittest
from pathlib import Path

from evoforge.config import load_config, redact
from evoforge.errors import ConfigInvalidError, ConfigNotFoundError


class ConfigTests(unittest.TestCase):
    def test_defaults(self):
        self.assertEqual(load_config(environ={}).log_level, "INFO")

    def test_invalid_log_level_rejected(self):
        with self.assertRaises(ConfigInvalidError):
            load_config(environ={"EVOFORGE_LOG_LEVEL": "TRACE"})

    def test_invalid_toml_has_stable_error(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.toml"
            path.write_text("[app\nname='broken'", encoding="utf-8")
            with self.assertRaises(ConfigInvalidError):
                load_config(path, environ={})

    def test_missing_file_has_stable_error(self):
        with self.assertRaises(ConfigNotFoundError):
            load_config("this-file-does-not-exist.toml", environ={})

    def test_non_table_section_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.toml"
            path.write_text('app = "wrong-type"', encoding="utf-8")
            with self.assertRaises(ConfigInvalidError):
                load_config(path, environ={})

    def test_unknown_section_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.toml"
            path.write_text('[appp]\nname="typo"', encoding="utf-8")
            with self.assertRaises(ConfigInvalidError):
                load_config(path, environ={})

    def test_unknown_key_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.toml"
            path.write_text('[logging]\nlevle="INFO"', encoding="utf-8")
            with self.assertRaises(ConfigInvalidError):
                load_config(path, environ={})

    def test_wrong_value_type_rejected(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.toml"
            path.write_text('[logging]\nlevel=5', encoding="utf-8")
            with self.assertRaises(ConfigInvalidError):
                load_config(path, environ={})

    def test_empty_environment_override_rejected(self):
        with self.assertRaises(ConfigInvalidError):
            load_config(environ={"EVOFORGE_APP_NAME": "  "})

    def test_secret_redaction(self):
        self.assertEqual(
            redact({"api_key": "x", "nested": {"password": "y"}}),
            {"api_key": "[REDACTED]", "nested": {"password": "[REDACTED]"}},
        )

    def test_toml_and_environment_precedence(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "app.toml"
            path.write_text(
                '[app]\nname="From TOML"\n[logging]\nlevel="WARNING"',
                encoding="utf-8",
            )
            config = load_config(path, environ={"EVOFORGE_APP_NAME": "From ENV"})
            self.assertEqual(config.name, "From ENV")
            self.assertEqual(config.log_level, "WARNING")


if __name__ == "__main__":
    unittest.main()
