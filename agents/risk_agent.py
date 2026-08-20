from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Risk register agent: list risks present in materials."""


class RiskAgent(BaseAgent):
    name = "risk"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Pack {pack_id}\n\n## Prior\n{self.memory.read_note(f'{pack_id}_kpi')}\n\n"
            f"## Brief\n{self.memory.read_brief(pack_id)}\n\nrisk."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{pack_id}_risk", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
