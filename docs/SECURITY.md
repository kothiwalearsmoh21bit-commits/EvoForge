# Security boundaries and threat notes

## Current posture
EvoForge 0.1 is a local application skeleton. It is not a sandbox, privilege boundary, credential vault, or tamper-proof audit system.

## Logging
- Structured fields are recursively redacted when keys contain common secret markers.
- Free-form message strings are not scanned reliably; callers must never include credentials or tokens in messages.
- Logs are ordinary local files, subject to OS permissions and local-user tampering.
- Rotation, retention, multi-process locking, and tamper evidence are not implemented.

## Configuration
- Do not commit `.env`, local `config/app.toml`, credentials, tokens, or private keys.
- Environment variables may be visible to processes with sufficient local privileges.
- Error output intentionally avoids echoing parser exception details that may contain local file context.

## Execution
- No subprocess execution, dynamic plugin loading, network access, or autonomous action system is included in Milestone 0.1.
- No OS-level isolation or capability enforcement is provided.
- Do not treat application role labels or future policy objects as authorization until enforced independently.

## Reporting
Report security issues privately to the repository owner; do not include live secrets in issue reports or commits.
