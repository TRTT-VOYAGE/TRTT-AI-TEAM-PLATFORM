# Platform Architecture

## Status
**BLUEPRINT — NOT A DEPLOYED PLATFORM**

## Design goal
Provide a discoverable catalogue and governed orchestration model for a growing collection of agents, repositories, and workflows.

## Logical layers

1. **Experience layer** — owner dashboard, service catalogue, workflow visibility.
2. **Control plane** — registries, policy evaluation, approvals, scheduling metadata.
3. **Orchestration layer** — workflow state machine, retries, idempotency, event handling.
4. **Agent capability layer** — narrowly scoped tools and task handlers.
5. **Evidence layer** — immutable run metadata, logs, test results, provenance.
6. **Infrastructure layer** — separately selected runtime, storage, secrets, and monitoring.

## Core entities
- Agent: a named capability with owner, scope, permitted tools, and lifecycle state.
- Repository: a source-controlled unit with purpose, stewardship, and risk tier.
- Workflow: a versioned sequence of steps with explicit triggers and approval gates.
- Run: one bounded execution instance with inputs, outputs, status, and evidence references.

## Design constraints
- Registries are descriptive metadata, not executable permissions.
- A workflow must declare side effects before implementation.
- Human approval is required for consequential external actions unless a separately approved policy explicitly delegates them.
- No implicit cross-repository write access.
- Every run must have a correlation ID and terminal status.
- Retry behavior must be idempotent or explicitly guarded.

## Evolution path
1. Stabilize schemas and catalogue metadata.
2. Add deterministic offline validators.
3. Build read-only catalogue views.
4. Prototype one synthetic workflow with no external side effects.
5. Review runtime isolation, identity, secrets, and audit design.
6. Only then consider bounded integrations and deployment proposals.
