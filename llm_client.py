from __future__ import annotations
import os
import re
from dataclasses import dataclass
from typing import Dict
from config import AgentConfig, DEFAULT_MODEL, MAX_TOKENS


@dataclass
class LLMResponse:
    text: str
    model: str
    offline: bool
    usage: Dict[str, int]


class LLMClient:
    def __init__(self, config: AgentConfig):
        self.config = config
        self.offline = config.offline or not (
            config.api_key or os.getenv("ANTHROPIC_API_KEY")
        )
        self._client = None
        if not self.offline:
            try:
                import anthropic

                self._client = anthropic.Anthropic(
                    api_key=config.api_key or os.getenv("ANTHROPIC_API_KEY")
                )
            except Exception:
                self.offline = True

    def complete(self, system: str, user: str, **kwargs) -> LLMResponse:
        if self.offline:
            return self._offline(system, user)
        model = kwargs.get("model") or self.config.model or DEFAULT_MODEL
        msg = self._client.messages.create(
            model=model,
            max_tokens=kwargs.get("max_tokens") or self.config.max_tokens or MAX_TOKENS,
            temperature=self.config.temperature,
            system=system,
            messages=[{"role": "user", "content": user}],
        )
        text = "".join(b.text for b in msg.content if hasattr(b, "text"))
        return LLMResponse(
            text=text,
            model=model,
            offline=False,
            usage={
                "input_tokens": getattr(msg.usage, "input_tokens", 0),
                "output_tokens": getattr(msg.usage, "output_tokens", 0),
            },
        )

    def _offline(self, system: str, user: str) -> LLMResponse:
        s = system.lower()
        m = re.search(r"(BRD-[\w-]+)", user)
        pid = m.group(1) if m else "BRD-XXXX"
        if "intake" in s:
            role = "intake"
        elif "agenda" in s:
            role = "agenda"
        elif "kpi" in s:
            role = "kpi"
        elif "risk" in s:
            role = "risk"
        elif "governance" in s:
            role = "governance"
        elif "decision" in s:
            role = "decisions"
        elif "narrative" in s or "memo" in s:
            role = "narrative"
        else:
            role = "gate"
        t = {
            "intake": f"## Intake ({pid})\n- Board pack request normalized from file\n",
            "agenda": f"## Agenda ({pid})\n1. Prior minutes\n2. KPI review\n3. Risks\n4. Decisions\n",
            "kpi": f"## KPI summary ({pid})\n- Metrics limited to brief file\n",
            "risk": f"## Risk register ({pid})\n- Top risks from materials only\n",
            "governance": f"## Governance notes ({pid})\n- Quorum and conflict process reminders\n",
            "decisions": f"## Decisions requested ({pid})\n- Approve priorities listed in brief\n",
            "narrative": f"## Cover memo ({pid})\nDirectors, attached is the operational summary for discussion.\n",
            "gate": f"## Gate ({pid})\n- Ready for human chair/CFO review\n",
        }[role]
        return LLMResponse(
            text=t,
            model="offline-standin",
            offline=True,
            usage={"input_tokens": 0, "output_tokens": len(t.split())},
        )
