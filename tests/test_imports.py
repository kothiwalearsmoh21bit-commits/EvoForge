import unittest

from evoforge import __version__
from evoforge.application import Application, ApplicationState
from evoforge.config import AppConfig


class ImportTests(unittest.TestCase):
    def test_package_version(self):
        self.assertEqual(__version__, "0.1.0")

    def test_application_starts_without_model(self):
        app = Application(AppConfig())
        status = app.start()
        self.assertEqual(status["model"], "NOT_CONFIGURED")
        self.assertEqual(app.state, ApplicationState.RUNNING)

    def test_stopped_instance_cannot_restart(self):
        app = Application(AppConfig())
        app.stop()
        with self.assertRaises(RuntimeError):
            app.start()


if __name__ == "__main__":
    unittest.main()
