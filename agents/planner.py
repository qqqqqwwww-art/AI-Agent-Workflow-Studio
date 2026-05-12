from __future__ import annotations

from typing import Any, Dict
from .base import BaseAgent, AgentResult


class PlannerAgent(BaseAgent):
    name = "planner_agent"
    role = "任务规划 Agent"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        topic = state.get("topic", "未命名主题")
        platform = state.get("platform", "通用平台")
        audience = state.get("audience", "普通用户")
        goal = state.get("goal", "生成一份结构完整、可直接使用的内容方案")

        plan = [
            {"step": 1, "name": "需求识别", "action": f"明确主题《{topic}》的目标、受众和平台约束"},
            {"step": 2, "name": "资料整理", "action": "从输入素材中提取关键词、观点和可传播信息"},
            {"step": 3, "name": "结构搭建", "action": "生成适合平台的内容框架和叙事顺序"},
            {"step": 4, "name": "内容生成", "action": "产出正文、要点、脚本或图文方案"},
            {"step": 5, "name": "视觉策划", "action": "输出封面、配图、海报或短视频分镜提示词"},
            {"step": 6, "name": "质量审查", "action": "检查逻辑、表达、平台适配和可读性"},
            {"step": 7, "name": "归档交付", "action": "保存为 Markdown 与 JSON，方便二次编辑和提交"},
        ]

        deliverables = [
            "内容定位与受众分析",
            "结构化正文",
            "标题与开头钩子",
            "视觉设计提示词",
            "质量审查意见",
            "可归档结果文件",
        ]

        return AgentResult(
            agent_name=self.name,
            summary=f"已为主题《{topic}》生成面向{platform}的多 Agent 执行计划。",
            data={
                "topic": topic,
                "platform": platform,
                "audience": audience,
                "goal": goal,
                "plan": plan,
                "deliverables": deliverables,
            },
            logs=[self.log("完成任务目标识别与流程拆解")],
        )
