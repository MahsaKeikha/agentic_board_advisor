#!/usr/bin/env python3
from __future__ import annotations
import argparse
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from config import AgentConfig
from orchestrator import BoardOrchestrator


def main() -> int:
    p = argparse.ArgumentParser(description="Agentic Board Advisor F23")
    p.add_argument("--pack", required=True)
    p.add_argument("--offline", action="store_true", default=True)
    p.add_argument("--live", action="store_true")
    p.add_argument("--ship", action="store_true")
    args = p.parse_args()
    config = AgentConfig(offline=not args.live, api_key=os.getenv("ANTHROPIC_API_KEY"))
    report = BoardOrchestrator(config).run(args.pack, ship=args.ship)
    print("ok:", report.ok)
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
