# Architecture — Milestone 0.1

## Purpose

Provide a small, deterministic, model-independent application foundation that later projects may inspect and selectively reuse. EvoForge is not an agent framework or a universal runtime.

## Runtime flow

```text
CLI arguments
    |
    v
Configuration loader
    |-- built-in defaults
    |-- optional TOML
    |-- EVOFORGE_* environment overrides
    v
Validated AppConfig
    |
    +--> config command: print effective non-secret settings; no file logging
    |
    +--> diagnostics: configure JSONL logger -> start Application -> report status
```

## Modules

- `config.py`: immutable configuration, strict schema validation, environment precedence, best-effort structured redaction.
- `errors.py`: stable error-code base and configuration errors.
- `logging_setup.py`: one process-local JSON-lines file handler; repeated configuration is idempotent.
- `application.py`: minimal CREATED/RUNNING/STOPPED lifecycle.
- `cli.py`: command parsing and safe user-facing error messages.
- `__main__.py`: module entry point.

## Explicit non-goals

No model inference, agent loop, planner, tool execution, plugin loader, memory store, browser, voice, web server, database, vector search, distributed protocol, self-modification, or privilege management.

## Trust boundaries

All configuration and future extensions are untrusted inputs. The application currently has no OS sandbox or capability enforcement. Structured redaction is best-effort only; free-form log messages are not scrubbed. The log file is mutable by the local user and is not an audit-grade record.

## Reuse policy

Other portfolio projects may copy design patterns or adopt a future stable interface only after reviewing their own requirements, threat model and dependency budget. EvoForge is not a mandatory dependency, and no other project is being modified by this milestone.
