from __future__ import annotations

from typing import Any, Dict, List
from .base import BaseAgent, AgentResult


class ReviewerAgent(BaseAgent):
    name = "reviewer_agent"
    role = "质量审查 Agent"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        checks: List[Dict[str, str]] = []
        score = 100

        required_agents = [
            "planner_agent",
            "research_agent",
            "content_agent",
            "visual_agent",
            "title_agent",
        ]
        for agent in required_agents:
            if agent not in state:
                checks.append({"level": "high", "issue": f"缺少 {agent} 输出", "suggestion": "请重新运行完整工作流。"})
                score -= 15

        content = state.get("content_agent", {}).get("data", {})
        if len(content.get("sections", [])) < 3:
            checks.append({"level": "medium", "issue": "正文结构偏少", "suggestion": "建议至少包含痛点、方法、效果、扩展四部分。"})
            score -= 8

        titles = state.get("title_agent", {}).get("data", {}).get("titles", [])
        if len(titles) < 5:
            checks.append({"level": "medium", "issue": "标题数量不足", "suggestion": "建议生成 8-10 个不同角度标题。"})
            score -= 5

        visual = state.get("visual_agent", {}).get("data", {}).get("visual_prompts", [])
        if not visual:
            checks.append({"level": "medium", "issue": "缺少视觉提示词", "suggestion": "建议补充封面图、流程图和界面概念图提示词。"})
            score -= 6

        if not checks:
            checks.append({"level": "pass", "issue": "未发现明显结构问题", "suggestion": "可以作为项目原型展示材料使用。"})

        strengths = [
            "项目不是单次对话，而是完整工作流，适合体现 Agent 使用深度。",
            "模块职责清晰，有助于后续扩展真实 LLM、知识库和外部工具。",
            "包含流程图、代码结构、示例输出和提交文案，证明材料较完整。",
        ]

        return AgentResult(
            agent_name=self.name,
            summary=f"质量审查完成，综合评分 {max(score, 0)}/100。",
            data={
                "score": max(score, 0),
                "checks": checks,
                "strengths": strengths,
                "recommendation": "建议提交时突出多 Agent 协作、流程自动化、可复用模板和可扩展产品化能力。",
            },
            logs=[self.log("完成质量审查")],
        )
