from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Decisions agent: list decisions requested of the board."""


class DecisionsAgent(BaseAgent):
    name = "decisions"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        user = (
            f"Pack {pack_id}\n\n## Prior\n{self.memory.read_note(f'{pack_id}_governance')}\n\n"
            f"## Brief\n{self.memory.read_brief(pack_id)}\n\ndecisions."
        )
        resp = self._complete(SYSTEM, user)
        path = self.memory.write_note(f"{pack_id}_decisions", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
