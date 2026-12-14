# Cross-project reuse contract (draft)

Status: reference guidance only; not a stable API or mandatory dependency.

## Reusable patterns
- Explicit configuration precedence and strict validation.
- Stable error codes for expected application failures.
- Structured JSON-lines diagnostic events with cautious secret handling.
- Small explicit lifecycle states.
- Unit tests and reproducible CI checks.

## Adoption rules
1. A consuming project must preserve its own identity, requirements, release lifecycle and architecture.
2. Reuse must be versioned and documented; do not copy hidden assumptions.
3. Review data sensitivity, operating system, deployment model and threat model before adopting logging or configuration.
4. Do not treat the logger as a secure audit system or the application lifecycle as an authorization system.
5. Do not introduce EvoForge as a runtime dependency unless the consuming project explicitly benefits and the dependency is approved.
6. Any future shared package API requires a separate compatibility proposal, semantic versioning policy and migration tests.

## Not provided
No shared SDK, plugin interface, authorization protocol, agent framework, memory schema or cross-project RPC contract exists in Milestone 0.1.
