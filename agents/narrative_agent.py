from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Narrative agent: short cover memo draft."""


class NarrativeAgent(BaseAgent):
    name = "narrative"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Pack {pack_id}\n\n## Agenda\n{self.memory.read_note(f'{pack_id}_agenda')}\n\n"
            f"## KPI\n{self.memory.read_note(f'{pack_id}_kpi')}\n\n"
            f"## Risks\n{self.memory.read_note(f'{pack_id}_risk')}\n\nCover memo."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_draft(f"{pack_id}_memo", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
