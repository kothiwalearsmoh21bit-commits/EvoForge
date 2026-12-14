# EvoForge

**Phase 0 · Milestone 0.1 — Clean Initialization**

EvoForge is a model-free, local-first Python foundation. Its default application starts without an AI model, GPU, network connection, database, or third-party runtime dependency.

## Status

This is a clean-room implementation of the recovered Phase 0 plan. It is not a modification of any historical owner workstation repository. This repository is the canonical source workspace.

- Milestone: 0.1
- Version: 0.1.0
- Maturity: implementation baseline; CI-tested on Windows and Ubuntu with Python 3.12/3.13; awaiting owner adoption
- License: decision pending; no permission to relicense or redistribute is implied

## Requirements

- Python 3.12 or newer
- Runtime uses only the Python standard library

## Run

```bash
python -m evoforge --version
python -m evoforge --help
python -m evoforge diagnostics
python -m evoforge config
```

Optional config path:

```bash
python -m evoforge --config config/app.example.toml diagnostics
```

## Configuration precedence

Built-in defaults < TOML file < `EVOFORGE_*` environment variables.

Secret-like configuration keys are redacted in structured fields and displayed effective configuration. Redaction is best-effort: arbitrary secrets embedded in free-form log messages cannot be reliably identified. Do not put credentials in command-line arguments or free-form messages.

## Development checks

```bash
python -m unittest discover -s tests -v
python -m compileall -q src tests
```

## Build note

The runtime has no third-party dependencies. Building a wheel uses the PEP 517 build backend declared in `pyproject.toml` (setuptools); an isolated/offline build requires that build backend to be available in the build environment.

## Scope boundary

Milestone 0.1 intentionally excludes agents, skill generation, self-modification, multi-agent orchestration, advanced memory, browser/voice, web server, vector database, and distributed systems.

## Security boundary

This is an ordinary Python application foundation, not an OS sandbox or security boundary. File logging is single-process and does not provide tamper-proof audit storage, rotation, or multi-process coordination. Review `docs/SECURITY.md` before deployment.
