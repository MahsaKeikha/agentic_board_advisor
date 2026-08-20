from agents.base import BaseAgent, AgentResult

SYSTEM = """You are a board package workflow assistant. Not legal advice. Intake agent: normalize the board pack request from the file."""


class IntakeAgent(BaseAgent):
    name = "intake"

    def run(self, pack_id: str, **kwargs) -> AgentResult:
        result = AgentResult(ok=True, output="")
        raw = self.memory.read_brief(pack_id)
        if not raw:
            result.ok = False
            result.output = f"Pack {pack_id} not found"
            return result
        resp = self._complete(SYSTEM, f"Pack {pack_id}:\n\n{raw}\n\nIntake.")
        path = self.memory.write_note(f"{pack_id}_intake", resp.text)
        result.output = resp.text
        result.artifacts["path"] = str(path)
        return result
