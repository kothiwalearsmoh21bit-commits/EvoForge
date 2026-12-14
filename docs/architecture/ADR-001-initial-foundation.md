# ADR-001: Initial foundation

- Status: Implemented baseline; owner adoption remains pending
- Date: 2026-12-14

## Decision
Use a model-free, standard-library-first Python package with an explicit CLI, small typed configuration model, stable error codes, JSON-lines logging, minimal lifecycle and unit tests.

## Rationale
This creates a small reproducible base without imposing a model provider, database, cloud service, agent architecture or device-specific runtime on later projects.

## Explicit exclusions
Autonomous agents, generated skills, self-modification, multi-agent orchestration, advanced memory, browser/voice, web server, vector database and distributed systems.

## Consequences
Later projects may reuse selected interfaces only after reviewing their fit and versioning the integration. This ADR does not mandate universal adoption.
