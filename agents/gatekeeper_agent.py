from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Gatekeeper agent: readiness to circulate."""


class GatekeeperAgent(BaseAgent):
    name = "gate"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        from tools.checklist_tools import load_checklist, checklist_report
        from config import DRAFTS_DIR
        memo = ""
        p = DRAFTS_DIR / f"{pack_id}_memo.md"
        if p.exists():
            memo = p.read_text(encoding="utf-8")
        user = f"Pack {pack_id}\n\n## Memo\n{memo}\n\nGate."
        resp = self._complete(SYSTEM, user)
        items = load_checklist("circulate_gate.md")
        text = resp.text + ("\n\n" + checklist_report(items) if items else "")
        path = self.memory.write_export(f"{pack_id}_board_pack.md", text)
        result.output = text
        result.artifacts["path"] = str(path)
        return result
