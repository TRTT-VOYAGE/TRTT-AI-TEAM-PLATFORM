# Six-Team Operating Model and 20-Topic Assignment

**Status:** Planning blueprint — no team agent or runtime is deployed  
**Human Owner:** ABU TAHER  
**Coordinator:** DIAMOND KING ASSISTANT

## Purpose

Connect the canonical 20-topic information architecture to six responsibility teams. The six teams are Platform, Governance, Discovery (Spider Web), Quality / Audit, Workflow, and GitHub Operations (GitOps).

The team registry is the source of truth for team purpose, lead role, supporting agent catalogue entries, and owned topic IDs. The topic-team map is the source of truth for one primary team and any supporting teams per canonical topic.

## Team responsibilities

| Team | Primary responsibility | Lead catalogue role |
|---|---|---|
| Platform | Vision, architecture, service catalogue, control-centre design | Platform Architecture Agent |
| Governance | Team structure, authority, policy, security, knowledge governance | Governance and Policy Agent |
| Discovery (Spider Web) | Agent/repository discovery, catalogues, data lineage, dependencies | Discovery Catalogue Agent |
| Quality / Audit | Testing, evaluation, monitoring, audit and evidence | Quality and Evidence Agent |
| Workflow | Orchestration, workflows, tasks, CRM, ERP/EPM process contracts | Workflow Design Agent |
| GitHub Operations (GitOps) | Repository lifecycle, PRs, developer operations | GitHub Operations Agent |

## Assignment rules

1. Every topic ID in `registry/topics.json` must appear exactly once in `registry/topic-team-map.json`.
2. Each topic has exactly one primary team. Supporting teams are cross-functional contributors, not co-owners.
3. Team and agent assignments are planning metadata; they do not grant GitHub permissions, API access, credentials, or runtime authority.
4. DIAMOND KING ASSISTANT coordinates across all six teams. ABU TAHER remains the human owner and final authority.
5. The six specialist agent records are catalogue proposals only. All agent records remain `proposed`, with `read` and `propose` permissions only.
6. No team may self-approve its own work or bypass TheRules, required human reviews, CI checks, or repository controls.

## GitHub repository Topics metadata

The repository Topics section is GitHub discovery metadata, not the machine-readable 20-topic catalogue. The owner-provided screenshot/text showed 19 selected tags. It did not include a dedicated `platform-vision` tag; several tags are aliases or have spelling differences (for example `agent-orchestrator`, `service-catalog`, and `quality-evalution`). These tags are not silently treated as canonical topic IDs. The canonical set remains the 20 records in `registry/topics.json`.

## Lifecycle

A team may move from planned design to reviewed/enabled only after its scope, lead, permissions, tools, tests, and operational controls are separately approved. This PR only connects the catalogues and documents the assignments; it does not deploy agents or enable workflows.

## Machine-readable records

- [Team Registry](../../registry/teams.json)
- [Topic-to-Team Map](../../registry/topic-team-map.json)
- [Agent Registry](../../registry/agents.json)
- [Canonical 20-Topic Registry](../../registry/topics.json)
