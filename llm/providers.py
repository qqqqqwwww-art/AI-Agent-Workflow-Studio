from __future__ import annotations

from dataclasses import dataclass
from typing import Optional


@dataclass
class LocalRuleBasedProvider:
    """本地规则模式。

    说明：
    - 不依赖外部 API Key，方便提交演示；
    - 后续可以替换为真实 LLM Provider；
    - 保留 generate 接口，方便平滑扩展。
    """

    name: str = "local_rule_based"

    def generate(self, prompt: str, system: Optional[str] = None) -> str:
        prefix = "本地规则模式输出："
        if system:
            prefix += f"[{system[:20]}] "
        return prefix + prompt[:500]
