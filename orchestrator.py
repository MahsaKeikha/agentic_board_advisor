from __future__ import annotations
from dataclasses import dataclass, field
from typing import List, Optional
from config import AgentConfig
from memory import BoardMemory
from llm_client import LLMClient
from agents.intake_agent import IntakeAgent
from agents.agenda_agent import AgendaAgent
from agents.kpi_agent import KPIAgent
from agents.risk_agent import RiskAgent
from agents.governance_agent import GovernanceAgent
from agents.decisions_agent import DecisionsAgent
from agents.narrative_agent import NarrativeAgent
from agents.gatekeeper_agent import GatekeeperAgent

@dataclass
class RunReport:
    pack_id: str
    steps: List[str] = field(default_factory=list)
    ok: bool = True
    def log(self, msg: str) -> None:
        self.steps.append(msg)
        print(f"[board-advisor] {msg}")

class BoardOrchestrator:
    def __init__(self, config: Optional[AgentConfig] = None):
        self.config = config or AgentConfig()
        self.config.ensure_dirs()
        self.memory = BoardMemory()
        self.llm = LLMClient(self.config)
        self.agents = [
            ("intake", IntakeAgent(self.config, self.memory, self.llm)),
            ("agenda", AgendaAgent(self.config, self.memory, self.llm)),
            ("kpi", KPIAgent(self.config, self.memory, self.llm)),
            ("risk", RiskAgent(self.config, self.memory, self.llm)),
            ("governance", GovernanceAgent(self.config, self.memory, self.llm)),
            ("decisions", DecisionsAgent(self.config, self.memory, self.llm)),
            ("narrative", NarrativeAgent(self.config, self.memory, self.llm)),
            ("gatekeeper", GatekeeperAgent(self.config, self.memory, self.llm)),
        ]
    def run(self, pack_id: str, *, ship: bool = False) -> RunReport:
        report = RunReport(pack_id=pack_id)
        for name, agent in self.agents:
            r = agent.run(pack_id)
            report.log(f"{name}: {'ok' if r.ok else 'FAIL'}")
            if not r.ok:
                report.ok = False
                return report
        if ship:
            self.memory.write_export(f"{pack_id}_APPROVED.txt", f"Approved board pack {pack_id}\n")
            report.log("APPROVED flag written")
        else:
            report.log("HUMAN GATE: review board_pack.md then --ship if circulating")
        return report
