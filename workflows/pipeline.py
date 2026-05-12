from __future__ import annotations

from dataclasses import asdict
from typing import Any, Dict, List

from agents import (
    PlannerAgent,
    ResearchAgent,
    ContentAgent,
    VisualAgent,
    TitleAgent,
    ReviewerAgent,
    ArchiveAgent,
)


class AgentWorkflowPipeline:
    """多 Agent 工作流编排器。"""

    def __init__(self, archive: bool = True):
        self.agents = [
            PlannerAgent(),
            ResearchAgent(),
            ContentAgent(),
            VisualAgent(),
            TitleAgent(),
            ReviewerAgent(),
        ]
        if archive:
            self.agents.append(ArchiveAgent())

    def run(self, task: Dict[str, Any]) -> Dict[str, Any]:
        state: Dict[str, Any] = dict(task)
        execution_trace: List[str] = []

        for agent in self.agents:
            result = agent.run(state)
            state[result.agent_name] = asdict(result)
            execution_trace.extend(result.logs)

        state["execution_trace"] = execution_trace
        return state
