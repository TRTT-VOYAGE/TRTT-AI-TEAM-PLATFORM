# TRTT AI Team Platform

**An open, owner-governed platform blueprint for coordinating AI agents, repositories, services, and workflows across the DR-DK Sovereign AI OS ecosystem.**

Human owner: **ABU TAHER**  
Platform coordinator identity: **DIAMOND KING ASSISTANT**

> **Repo Name:** TRTT-VOYAGE/TRTT-AI-TEAM-PLATFORM  
> **Job:** Governed information architecture, registries, and blueprints for the TRTT AI team platform; no production runtime is claimed.  
> **Connects To:** Discovery references to DR-DK SOVEREIGN AI OS and TheRules; no runtime, API, shared-data, or deployment dependency is verified by this catalogue.  
> **Input:** Owner-approved goals, repository metadata, topic definitions, and reviewed platform specifications.  
> **Output:** Version-controlled documentation, schemas, catalogues, and reviewable pull requests.  
> **Rule:** [TheRules — Owner-Governed GitOps Pipeline](https://github.com/TRTT-VOYAGE/TheRules/blob/main/docs/governance/OWNER-GOVERNED-GITOPS-PIPELINE.md)

## Purpose

This repository defines the control-plane foundation for a modular AI team. It takes inspiration from:
- **Backstage-style service catalogues** for discovering and owning software components.
- **n8n-style workflow orchestration** for explicit triggers, steps, approvals, and outcomes.
- **Agent registries** for describing bounded capabilities and responsibility.

This repository is a specification and starter implementation. It is **not** a deployed agent runtime, hosted workflow engine, or autonomous production system.

## First principles

1. The human Owner retains final authority over scope, access, risk, and release.
2. Agents are capability descriptions until a separately reviewed runtime exists.
3. Least privilege: no secret, token, or broad write permission belongs in registry data.
4. Work is bounded, observable, reproducible, and evidence-backed.
5. Every workflow declares its trigger, inputs, side effects, approval gates, failure path, and output.
6. Repository count is not a success metric; each repository must have a distinct owner, purpose, and maintenance plan.
7. No production deployment, external publication, billing commitment, or account/security change is authorized by this blueprint.

## Platform map

| Area | Responsibility |
|---|---|
| Agent Registry | Capability, scope, owner, and lifecycle metadata |
| Repository Catalogue | Repository purpose, tier, and stewardship |
| Workflow Catalogue | Trigger-to-outcome specifications and approval gates |
| Governance | Authority, permissions, risk boundaries |
| Quality | Schema validation, tests, and evidence records |
| 20-Topic Architecture | Fixed main-topic taxonomy, subtopics, delivery phases, and dependency map |

## 20-topic information architecture

The platform uses exactly 20 Main Topics. Further expansion is organized as subtopics and modules beneath these topics—not as additional Main Topics.

- [20-Topic Platform Roadmap](docs/architecture/20-TOPIC-PLATFORM-ROADMAP.md)
- [Machine-readable Topic Registry](registry/topics.json)
- [Topic JSON Schema](schemas/topic.schema.json)

## Repository layout

- `registry/`: machine-readable catalogues.
- `schemas/`: JSON Schema contracts for registry records.
- `docs/architecture/`: platform and orchestration design.
- `docs/governance/`: authority and permission rules.
- `docs/operations/`: evidence and contribution standards.
- `tests/`: offline validation tests.

## Local validation

Requires Python 3.10+; no third-party packages are needed.

```bash
python -m unittest discover -s tests -v
```

Validate registry JSON:

```bash
python -m json.tool registry/agents.json
python -m json.tool registry/repositories.json
python -m json.tool registry/workflows.json
python -m json.tool registry/topics.json
```

## Current status

- Architecture and governance: initial blueprint.
- Registries: illustrative starter records only; not proof of running agents or integrations.
- 20-topic taxonomy: planning catalogue; all topics are **PLANNED**, not implemented modules.
- Validation: offline tests are intended to validate structural invariants only.
- Runtime, deployment, external integrations, and production automation: **NOT IMPLEMENTED**.

## Contribution path

1. Propose one focused change.
2. Identify affected agent, repository, workflow, topic, and schema records.
3. Include tests and evidence appropriate to the change.
4. Open a pull request against `main`.
5. Preserve required GitHub checks and human review rules.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and the governance documents.

---

**TRTT VOYAGE**  
**RISE FROM ASHES | BUILD THE REAL OS-AI**  
Truth First. Evidence Always.

## Six-team operating model

The 20 canonical topics are assigned to six responsibility teams: Platform, Governance, Discovery (Spider Web), Quality / Audit, Workflow, and GitHub Operations (GitOps). DIAMOND KING ASSISTANT coordinates; ABU TAHER remains Human Owner. These are planning assignments only—agent runtime and workflow execution are **NOT IMPLEMENTED**.

- [Six-Team Operating Model](docs/architecture/SIX-TEAM-OPERATING-MODEL.md)
- [Team Registry](registry/teams.json)
- [Topic-to-Team Map](registry/topic-team-map.json)
- [Team Registry Schema](schemas/team.schema.json)
- [Topic-to-Team Map Schema](schemas/topic-team-map.schema.json)
