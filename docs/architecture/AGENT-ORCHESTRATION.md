# Agent Orchestration Model

## Status
**CONCEPTUAL CONTRACT — NO RUNNING ORCHESTRATOR CLAIMED**

## Lifecycle
`PROPOSED → REVIEWED → ENABLED → RUNNING → SUCCEEDED | FAILED | BLOCKED | CANCELLED`

An agent remains PROPOSED until its owner, scope, tool boundary, input/output contract, and tests are reviewed.

## Workflow envelope
Each run should record:
- `run_id` and `workflow_id`
- workflow version and trigger source
- declared inputs and data classification
- initiating identity and authorization reference
- steps attempted and side effects requested
- approval decisions
- start/end timestamps and terminal status
- evidence and error references

## Execution rules
- Validate input against a schema before dispatch.
- Apply policy before each side-effecting step, not only at workflow start.
- Use idempotency keys for retryable mutations.
- Enforce timeouts, bounded retries, and cancellation.
- Stop on missing authority, unknown permissions, or failed safety checks.
- Never interpret a descriptive registry entry as an access token or grant.

## Human approval gates
Require explicit human approval for data deletion, public publication, production deployment, permission changes, financial commitments, or external messages unless a separately documented and valid delegation covers the exact action.

## Failure handling
Failures must preserve evidence, identify the last completed step, avoid unsafe automatic retries, and expose a recoverable status. A failed workflow must not be reported as successful.
