from __future__ import annotations

from typing import Any, Dict
from .base import BaseAgent, AgentResult


class VisualAgent(BaseAgent):
    name = "visual_agent"
    role = "视觉设计 Agent"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        topic = state.get("topic", "AI Agent 工作流")
        platform = state.get("platform", "通用平台")

        visual_prompts = [
            {
                "scene": "项目封面图",
                "prompt": f"横版 16:9，高级科技感海报，主题为《{topic}》，画面包含多 Agent 节点、自动化工作流、知识库、内容生产面板，深蓝与紫色渐变背景，白色发光线条连接各模块，现代 SaaS 产品视觉风格，干净、专业、高级，不要卡通风，不要杂乱文字。",
            },
            {
                "scene": "工作流架构图",
                "prompt": "横版 16:9，展示用户输入、任务规划 Agent、资料整理 Agent、内容生成 Agent、视觉设计 Agent、标题优化 Agent、质量审查 Agent、归档输出之间的流程关系，白色背景，蓝紫渐变模块，圆角矩形，箭头清晰，适合项目汇报和申请材料。",
            },
            {
                "scene": "产品界面概念图",
                "prompt": "现代 Web Dashboard 界面，左侧为任务输入区，中间为 Agent 执行进度，右侧为标题、正文、视觉提示词和审查分数输出卡片，深色侧边栏，浅色内容区，SaaS 产品原型风格，清晰可读。",
            },
        ]

        design_rules = [
            "视觉风格应偏 SaaS 产品、AI 工作台、知识自动化平台，而不是普通自媒体工具。",
            "证明材料优先展示流程图、代码结构和运行输出，避免只放聊天截图。",
            f"如果用于{platform}展示，建议同时准备一张封面图和一张架构图。",
        ]

        return AgentResult(
            agent_name=self.name,
            summary="已生成视觉设计方案和图片提示词。",
            data={
                "visual_prompts": visual_prompts,
                "design_rules": design_rules,
            },
            logs=[self.log("完成视觉方案设计")],
        )
