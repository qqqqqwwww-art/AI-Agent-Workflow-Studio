from __future__ import annotations

from typing import Any, Dict
from .base import BaseAgent, AgentResult


class TitleAgent(BaseAgent):
    name = "title_agent"
    role = "标题优化 Agent"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        topic = state.get("topic", "AI Agent 工作流")

        titles = [
            f"我做了一个把 AI 从问答升级成工作流的 Agent 系统：{topic}",
            "不是 AI 写文案，而是让多个 Agent 替你跑完整流程",
            "一个人也能拥有 AI 内容团队：多 Agent 自动化工作台原型",
            "从 Prompt 到 Workflow：我的 AI Agent 自动化项目实践",
            "把重复劳动交给 Agent：内容生产与知识整理自动化方案",
            "为什么普通 AI 问答不够用？我做了一个多 Agent 工作台",
            "面向知识工作者的 AI Agent OS：自动拆解、生成、校对和归档",
            "用多 Agent 协作提升内容生产效率：一个可运行的项目原型",
            "让 AI 不只会回答，而是会执行：多智能体工作流平台",
            "AI 自动化工作台：从主题输入到结构化交付的一站式流程",
        ]

        hooks = [
            "如果你每天都在反复写 Prompt，这个思路可能更值得尝试。",
            "真正提升效率的不是某一句神奇提示词，而是一套稳定工作流。",
            "我把内容生产拆成多个 Agent，让每个环节都能自动执行和检查。",
        ]

        return AgentResult(
            agent_name=self.name,
            summary="已生成多风格标题和开头钩子。",
            data={"titles": titles, "hooks": hooks},
            logs=[self.log("完成标题与钩子生成")],
        )
