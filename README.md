# EvoForge

**Phase 0 · Milestone 0.1 — Clean Initialization**

EvoForge is a model-free, local-first Python foundation. Its default application starts without an AI model, GPU, network connection, database, or third-party runtime dependency.

## Status

This is a clean-room implementation of the recovered Phase 0 plan. It is not a modification of any historical owner workstation repository. This repository is the canonical source workspace.

- Milestone: 0.1
- Version: 0.1.0
- Maturity: CI-verified on Windows and Ubuntu with Python 3.12/3.13; wheel build and isolated installation smoke-tested
- License: decision pending; no permission to relicense or redistribute is implied

## Requirements

- Python 3.12 or newer
- Runtime uses only the Python standard library

## Install from a checkout

For a local development install:

```bash
python -m pip install -e .
```

The editable install uses the PEP 517 build backend declared in `pyproject.toml` (setuptools). This is a build/install-time dependency, not a runtime dependency.

## Run

```bash
evoforge --version
evoforge --help
evoforge diagnostics
evoforge config
```

Alternatively, from the repository root without installing:

```bash
PYTHONPATH=src python -m evoforge --version
PYTHONPATH=src python -m evoforge diagnostics
PYTHONPATH=src python -m evoforge config
```

Optional config path:

```bash
evoforge --config config/app.example.toml diagnostics
```

## Configuration precedence

Built-in defaults < TOML file < `EVOFORGE_*` environment variables.

Unknown TOML sections and keys are rejected to catch misspellings rather than silently ignored. Secret-like configuration keys are redacted in structured fields and displayed effective configuration. Redaction is best-effort: arbitrary secrets embedded in free-form log messages cannot be reliably identified. Do not put credentials in command-line arguments or free-form messages.

## Development checks

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
```

GitHub Actions repeats tests, compilation and CLI smoke checks on Windows and Ubuntu for Python 3.12 and 3.13. A separate job builds a wheel and installs it into an isolated target without runtime dependencies.

## Scope boundary

Milestone 0.1 intentionally excludes agents, skill generation, self-modification, multi-agent orchestration, advanced memory, browser/voice, web server, vector database, and distributed systems.

## Security boundary

This is an ordinary Python application foundation, not an OS sandbox or security boundary. File logging is single-process and does not provide tamper-proof audit storage, rotation, or multi-process coordination. Review `docs/SECURITY.md` before deployment.
