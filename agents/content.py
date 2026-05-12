from __future__ import annotations

from typing import Any, Dict
from .base import BaseAgent, AgentResult


class ContentAgent(BaseAgent):
    name = "content_agent"
    role = "内容生成 Agent"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        topic = state.get("topic", "未命名主题")
        platform = state.get("platform", "通用平台")
        audience = state.get("audience", "知识工作者")
        planner = state.get("planner_agent", {}).get("data", {})
        research = state.get("research_agent", {}).get("data", {})
        keywords = research.get("keywords", [topic])

        opening = (
            f"很多人在使用 AI 时，还停留在‘问一句、答一句’的阶段。"
            f"但对于{audience}来说，真正有价值的不是单次生成，而是把复杂任务变成一套可复用的工作流。"
        )

        body_sections = [
            {
                "title": "一、它解决的不是写作问题，而是流程问题",
                "content": "内容生产往往包含选题、资料整理、结构搭建、正文生成、视觉策划、标题优化和校对归档等多个环节。单独使用 AI 虽然能提升局部效率，但难以保证整个流程稳定复用。多 Agent 工作流的价值在于把这些环节标准化，让每一步都有明确角色和输出。",
            },
            {
                "title": "二、多 Agent 分工让复杂任务更可控",
                "content": "系统将任务拆分给任务规划 Agent、资料整理 Agent、内容生成 Agent、视觉设计 Agent、标题优化 Agent、质量审查 Agent 和归档 Agent。每个 Agent 只负责一个明确环节，既降低了单个 Prompt 的复杂度，也让结果更容易检查和迭代。",
            },
            {
                "title": "三、从单点生成升级为自动化交付",
                "content": f"用户只需要输入主题，例如“{topic}”，系统就能自动生成执行计划、内容框架、正文草稿、视觉提示词、标题方案和质量审查意见。相比手动反复修改，这种方式更适合批量化、持续性、跨平台的内容生产。",
            },
            {
                "title": "四、可扩展为个人 AI 工作台或轻量 SaaS 原型",
                "content": "该系统当前可作为本地原型运行，后续可以接入网页检索、本地文件读取、知识库、自动发布接口和团队协作模块，进一步扩展为面向创作者、学生和小团队的 AI 自动化生产平台。",
            },
        ]

        call_to_action = "适合将本项目作为 AI Agent 原型提交：它有清晰痛点、完整流程、模块化代码、示例输出和后续商业化扩展空间。"

        return AgentResult(
            agent_name=self.name,
            summary=f"已生成面向{platform}的结构化内容草稿。",
            data={
                "opening": opening,
                "sections": body_sections,
                "keywords_used": keywords[:8],
                "call_to_action": call_to_action,
                "deliverables": planner.get("deliverables", []),
            },
            logs=[self.log("完成正文内容生成")],
        )
