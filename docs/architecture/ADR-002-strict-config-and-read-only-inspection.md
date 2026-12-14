# ADR-002: Strict configuration and read-only inspection

- Status: Implemented
- Date: 2026-12-14

## Context
Silently ignoring misspelled TOML keys can cause operators to believe a setting is active when it is not. The configuration inspection command should also be safe to use in scripts and should not create log files as a side effect.

## Decision
- Reject unknown top-level sections.
- Reject unknown keys in the supported [app] and [logging] sections.
- Reject invalid section types, empty values and unsupported logging levels with a stable configuration error.
- Keep the config command read-only: it prints the effective non-secret configuration and does not initialize logging or create directories.
- Keep diagnostics as the explicit command that initializes file logging and starts the application lifecycle.

## Consequences
Configuration typos fail early and visibly. Scripts can inspect configuration without creating log files. Future configuration extensions require deliberate schema and test updates.
