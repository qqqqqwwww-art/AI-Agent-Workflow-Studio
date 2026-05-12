from __future__ import annotations

import re
from collections import Counter
from typing import Any, Dict, List
from .base import BaseAgent, AgentResult


STOPWORDS = set("的 了 和 是 在 有 就 都 而 及 与 或 一个 一种 以及 通过 可以 用于 进行 需要 目标 项目 系统".split())


class ResearchAgent(BaseAgent):
    name = "research_agent"
    role = "资料整理 Agent"

    def _keywords(self, text: str, topic: str) -> List[str]:
        merged = f"{topic} {text}"
        tokens = re.findall(r"[\u4e00-\u9fa5A-Za-z0-9_\-]{2,}", merged)
        tokens = [t for t in tokens if t not in STOPWORDS and len(t) >= 2]
        common = [w for w, _ in Counter(tokens).most_common(12)]
        return common or [topic]

    def run(self, state: Dict[str, Any]) -> AgentResult:
        topic = state.get("topic", "未命名主题")
        source_text = state.get("source_text", "")
        keywords = self._keywords(source_text, topic)

        if source_text.strip():
            material_summary = source_text.strip()[:180] + ("..." if len(source_text.strip()) > 180 else "")
        else:
            material_summary = "用户未提供外部素材，系统基于主题进行通用内容策划。"

        insights = [
            f"主题核心可以围绕“{keywords[0]}”展开。",
            "内容需要体现问题意识：为什么需要自动化工作流，而不是单次 AI 问答。",
            "输出应突出效率提升、流程复用、质量控制和场景扩展。",
            "证明材料应优先展示工作流图、代码结构、运行结果和示例输出。",
        ]

        return AgentResult(
            agent_name=self.name,
            summary="已完成素材提取、关键词识别和内容方向归纳。",
            data={
                "keywords": keywords,
                "material_summary": material_summary,
                "insights": insights,
            },
            logs=[self.log("完成资料结构化整理")],
        )
