from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List
from datetime import datetime


@dataclass
class AgentResult:
    """标准化 Agent 输出。"""

    agent_name: str
    summary: str
    data: Dict[str, Any] = field(default_factory=dict)
    logs: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now().isoformat(timespec="seconds"))


class BaseAgent:
    """所有 Agent 的基类。"""

    name: str = "base_agent"
    role: str = "基础 Agent"

    def log(self, message: str) -> str:
        return f"[{self.name}] {message}"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        raise NotImplementedError
