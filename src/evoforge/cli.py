from __future__ import annotations

import json
import logging
from pathlib import Path

from evoforge import __version__
from evoforge.application import Application
from evoforge.config import load_config
from evoforge.logging_setup import configure_logging


def build_parser():
    import argparse

    parser = argparse.ArgumentParser(prog="evoforge", description="Model-free development foundation")
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    parser.add_argument("--config", type=Path, default=None, help="Optional TOML configuration file")
    sub = parser.add_subparsers(dest="command")
    sub.add_parser("diagnostics", help="Show local application diagnostics")
    sub.add_parser("config", help="Show effective non-secret configuration")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    try:
        config = load_config(args.config)
        logger = configure_logging(config.log_level, config.log_directory)
        app = Application(config)
        if args.command == "diagnostics":
            status = app.start()
            logger.info("Diagnostics requested", extra={"fields": status})
            print(json.dumps(status, indent=2, sort_keys=True))
        elif args.command == "config":
            print(json.dumps(config.as_dict(), indent=2, sort_keys=True))
        else:
            parser.print_help()
        return 0
    except Exception as exc:
        logging.getLogger("evoforge").error("Startup failed: %s", type(exc).__name__)
        print(f"ERROR [{getattr(exc, 'code', 'UNEXPECTED_ERROR')}]: operation failed")
        return 2
