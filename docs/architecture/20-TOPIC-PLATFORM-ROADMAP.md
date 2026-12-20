# 20-Topic Platform Information Architecture

**Status:** Planning blueprint — not a deployed platform  
**Human Owner:** ABU TAHER  
**Coordinator identity:** DIAMOND KING ASSISTANT  
**Canonical catalogue:** [`registry/topics.json`](../../registry/topics.json)

## Fixed information architecture

The platform has exactly 20 Main Topics. New detail belongs under a topic as a subtopic, module, schema, workflow, or versioned record; it does not create a 21st Main Topic. The machine-readable catalogue is the source of truth for topic IDs, numbering, purpose, phase, dependencies, and planning status.

## Delivery sequence

| Phase | Focus | Topics | Exit condition |
|---|---|---|---|
| 1 | Foundation and control contracts | 01–03, 08–09, 12–14 | Vision, architecture, ownership, governance, security, catalogue, knowledge, and data contracts reviewed |
| 2 | Agent and automation design | 04–07 | Agent, orchestration, workflow, and task contracts documented and validated |
| 3 | Engineering and quality | 10–11, 17 | Repository operations, developer checks, and evaluation approach documented with offline validation |
| 4 | Operations visibility | 15–16 | Dashboard information model, audit events, evidence, and incident model specified |
| 5 | Business and ecosystem modules | 18–20 | CRM, ERP/EPM, and TRTT integration proposals have scoped contracts and separate authorization gates |

Phase numbers are planning order, not claims that implementation is complete. A phase may be refined after dependency review, but the 20 Main Topic identities remain stable.

## Dependency rules

1. A topic may depend only on an existing topic ID in `registry/topics.json`.
2. Dependencies describe design prerequisites, not automatic runtime connections or permission grants.
3. Build and validate prerequisite contracts before dependent modules.
4. Cross-repository discovery links are not technical dependencies unless an API, package, shared-data contract, or runtime dependency is separately verified.
5. Business and external integration work remains a proposal until its data, security, operational, and approval contracts are reviewed.

## Standard delivery packet for each topic

Each topic should eventually have:
- A concise scope and non-goals document.
- Subtopic and module inventory.
- Input/output and dependency contracts.
- Owner/steward and permission boundary.
- Acceptance criteria and offline tests where applicable.
- Evidence record with repository, branch, commit SHA, checks, and truthful status.
- A focused PR for one coherent task in this repository.

## Status vocabulary

- **PASS:** the named check ran and passed against the stated revision.
- **FAIL:** the named check ran and failed.
- **NOT TESTED:** the check was not run.
- **BLOCKED:** a prerequisite or permission prevented the check.
- **TODO:** planned work remains incomplete.

## Explicit non-goals of this blueprint

This catalogue does not deploy agents, execute workflows, create external integrations, provision credentials, enable cross-repository writes, alter GitHub settings, or authorize production use. Those require separate designs, tests, permissions, and approvals.

## Topic index

See the [machine-readable topic catalogue](../../registry/topics.json) for all 20 titles, subtopics, dependencies, and phase assignments.
