from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Governance agent: process reminders only, not legal advice."""


class GovernanceAgent(BaseAgent):
    name = "governance"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Pack {pack_id}\n\n## Prior\n{self.memory.read_note(f'{pack_id}_risk')}\n\n"
            f"## Brief\n{self.memory.read_brief(pack_id)}\n\ngovernance."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{pack_id}_governance", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
