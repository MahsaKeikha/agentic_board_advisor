# Agentic Board Advisor (F23)

Multi agent workflow for **board packages**: agenda, KPI summary, risk register, governance notes, decision requests, narrative draft, and human gate before circulation.

Not legal advice. Not a substitute for directors duties.

## Quick start

```bash
cd agentic_board_advisor
python3 run_board.py --pack BRD-2026-Q2 --offline
```

## Agents

| Agent | Role |
|-------|------|
| Intake | Normalize board pack request |
| Agenda | Proposed agenda |
| KPI summary | Metrics narrative from file |
| Risk register | Top risks from file |
| Governance | Process and compliance reminders |
| Decisions | Decisions requested of the board |
| Narrative | Draft cover memo |
| Gatekeeper | Circulate checklist |
