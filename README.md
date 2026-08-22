# Agentic Board Advisor (F23)

A multi-agent board-package workflow that transforms a board brief into independently reviewable agenda, KPI, risk, governance, decision-request, and narrative artifacts before assembling a final package behind a human circulation gate.

The repository is a governance decision-support reference. It is not legal advice, does not determine directors' duties, and does not transfer fiduciary authority from directors, officers, counsel, or other accountable humans to an AI system.

## Problem and outcome

Board materials combine several different kinds of work: selecting agenda items, summarizing performance, surfacing risks, identifying governance concerns, framing decisions, and writing a coherent cover narrative. Combining all of these in one opaque generation step makes errors difficult to trace.

This system separates the work across specialized agents and produces:

- a normalized board-pack intake
- a proposed agenda
- a KPI narrative grounded in supplied material
- a risk register or risk summary
- governance and process reminders
- explicit decision requests for the board
- a draft cover memo
- a gated board pack for final human review

## Architecture

```text
board brief
    |
    v
Orchestrator
    |
    +--> Intake Agent
    +--> Agenda Agent
    +--> KPI Agent
    +--> Risk Agent
    +--> Governance Agent
    +--> Decisions Agent
    +--> Narrative Agent
    |
    v
Gatekeeper Agent
    |
    v
reviewable board pack
```

`orchestrator.py` coordinates the workflow. Specialized roles live in `agents/`, shared state is maintained by `memory.py`, reusable checklist capabilities live in `tools/`, and `checklists/circulate_gate.md` defines the final circulation control.

## Agents

| Agent | Responsibility | Typical artifact |
|---|---|---|
| Intake | Normalize the board-package request and supplied context | `notes/<pack>_intake.md` |
| Agenda | Propose an agenda based on the pack context | `notes/<pack>_agenda.md` |
| KPI | Summarize supplied metrics for board review | `notes/<pack>_kpi.md` |
| Risk | Surface material risks present in the supplied file | `notes/<pack>_risk.md` |
| Governance | Add governance, process, and compliance reminders | `notes/<pack>_governance.md` |
| Decisions | State the decisions or approvals being requested | `notes/<pack>_decisions.md` |
| Narrative | Draft the board cover memo from accumulated context | `drafts/<pack>_memo.md` |
| Gatekeeper | Assemble the package and enforce the circulation checklist | `exports/<pack>_board_pack.md` |

## Workflow

1. Load and normalize the board brief.
2. Build a proposed agenda.
3. Produce KPI and risk summaries as separate artifacts.
4. Add governance reminders without representing them as legal conclusions.
5. Extract or formulate explicit decision requests for human verification.
6. Draft the cover narrative from the accumulated artifacts.
7. Assemble the board pack.
8. Require authorized human review before circulation.

The intermediate artifacts make it possible to review the basis of the final memo rather than evaluating only polished prose.

## Quick start

Run the included example offline:

```bash
python3 run_board.py --pack BRD-2026-Q2 --offline
```

For live model-backed execution, configure `.env.example` and run:

```bash
python3 run_board.py --pack BRD-2026-Q2 --live
```

Generated materials remain drafts until reviewed and approved through the organization's actual governance process.

## Inputs and outputs

The sample workspace under `examples/sample_board/` shows the complete artifact chain:

```text
examples/sample_board/
├── briefs/
│   └── BRD-2026-Q2.md
├── notes/
│   ├── BRD-2026-Q2_intake.md
│   ├── BRD-2026-Q2_agenda.md
│   ├── BRD-2026-Q2_kpi.md
│   ├── BRD-2026-Q2_risk.md
│   ├── BRD-2026-Q2_governance.md
│   └── BRD-2026-Q2_decisions.md
├── drafts/
│   └── BRD-2026-Q2_memo.md
└── exports/
    └── BRD-2026-Q2_board_pack.md
```

This structure provides a lightweight provenance trail from the source brief through specialized analyses to the assembled package.

## Evidence discipline

Agents should distinguish facts supplied in the board brief from interpretation or suggested framing. They must not invent KPI values, risk status, board approvals, legal requirements, resolutions, voting outcomes, director views, or management commitments.

When authoritative evidence is missing, the workflow should flag the gap for the board-package owner rather than creating a plausible substitute.

## Tools and integrations

The current implementation uses small checklist and artifact utilities. Production extensions can integrate approved board portals, governance repositories, financial systems, risk registers, or document stores, but access should be scoped to the minimum required data.

Board materials commonly contain highly confidential information. Production integrations should include strong authentication, authorization, encryption, secrets management, retention controls, and immutable audit logging.

## Memory and context

`memory.py` shares prior artifacts with downstream agents while preserving specialized responsibilities. A production memory layer should track document versions, provenance, confidentiality classification, meeting identifiers, and access permissions so information from one board cycle or entity cannot leak into another.

## Human approval and escalation

The gatekeeper is a workflow control, not a substitute for corporate governance.

Before circulation, authorized reviewers should verify:

- KPI values and period definitions
- material risk descriptions and ownership
- whether privileged or confidential information is handled correctly
- governance statements with qualified counsel where required
- accuracy and completeness of requested board decisions
- conflicts of interest and required recusals where applicable
- whether resolutions or approvals require specific formal language
- consistency between the cover memo and supporting materials

Potential legal, fiduciary, disclosure, securities, privacy, or conflict issues should be escalated to the appropriate qualified professional.

## Safety and governance boundaries

This system should not autonomously cast votes, record board approvals, sign resolutions, determine fiduciary obligations, waive privilege, make securities disclosures, or circulate confidential board materials to unauthorized recipients.

The system must never represent generated governance reminders as definitive legal conclusions. Human directors and officers retain responsibility for deliberation and decision making.

## Evaluation and observability

Useful evaluation dimensions include:

- factual consistency with source materials
- KPI fidelity
- unsupported-claim rate
- risk traceability
- decision-request completeness
- contradiction rate between artifacts
- governance-boundary compliance
- narrative consistency
- circulation-gate compliance

Production observability should record source versions, artifact versions, agent execution state, model configuration, failures, reviewer actions, and approval events. Sensitive logs should follow the same confidentiality controls as the underlying board materials.

## Failure behavior

If source data is incomplete, conflicting, or unavailable, the workflow should stop or clearly mark the affected artifact. It should never fabricate a resolution, vote, KPI, legal requirement, or management commitment to make the package appear complete.

Prefer explicit states such as `board owner review required`, `source not provided`, `counsel review required`, or `decision wording not approved`.

## Extending the system

Potential extensions include:

- structured board-package schemas
- risk-register connectors
- deterministic KPI validation
- decision and resolution trackers
- meeting-calendar integration
- board action-item follow-up
- entity-specific governance policies
- automated consistency checks across package sections
- regression evaluation suites

Keep consequential governance actions outside autonomous agent authority and preserve a clear chain of evidence and approval.

## Example use cases

This architecture can support quarterly board packages, committee materials, governance review preparation, board decision-request tracking, risk committee preparation, and pre-read quality checks.

## Repository map

```text
agents/                  specialized board-package agents
checklists/              circulation criteria
examples/sample_board/   sample brief and generated artifacts
tools/                   checklist and workflow utilities
config.py                runtime configuration
llm_client.py            model access layer
memory.py                shared workflow context
orchestrator.py          multi-agent coordination
run_board.py             command-line entry point
```

## Design principles

1. Separate governance functions into inspectable specialist roles.
2. Preserve provenance from board source material to final narrative.
3. Never invent board facts, approvals, or legal conclusions.
4. Keep confidential information scoped and controlled.
5. Support offline execution for development and demonstration.
6. Treat AI output as draft decision support, not fiduciary authority.
7. Require explicit human approval before circulation.

## Responsible use

Use this repository to organize and review board-package workflows. Apply the organization's bylaws, policies, legal requirements, privilege practices, and formal board procedures independently. Directors, officers, counsel, and other authorized humans remain responsible for governance decisions and official board materials.