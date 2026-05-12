from __future__ import annotations

from pathlib import Path
from typing import Any, Dict
import json
from datetime import datetime
from .base import BaseAgent, AgentResult


class ArchiveAgent(BaseAgent):
    name = "archive_agent"
    role = "结果归档 Agent"

    def _render_markdown(self, state: Dict[str, Any]) -> str:
        topic = state.get("topic", "未命名主题")
        platform = state.get("platform", "通用平台")
        audience = state.get("audience", "知识工作者")
        content = state.get("content_agent", {}).get("data", {})
        titles = state.get("title_agent", {}).get("data", {})
        visual = state.get("visual_agent", {}).get("data", {})
        review = state.get("reviewer_agent", {}).get("data", {})
        research = state.get("research_agent", {}).get("data", {})

        lines = [
            f"# {topic}",
            "",
            f"- 平台：{platform}",
            f"- 受众：{audience}",
            f"- 生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "## 1. 关键词",
            "",
            ", ".join(research.get("keywords", [])),
            "",
            "## 2. 推荐标题",
            "",
        ]
        for i, title in enumerate(titles.get("titles", []), 1):
            lines.append(f"{i}. {title}")

        lines.extend(["", "## 3. 正文草稿", "", content.get("opening", "")])
        for sec in content.get("sections", []):
            lines.extend(["", f"### {sec['title']}", "", sec["content"]])
        lines.extend(["", f"> {content.get('call_to_action', '')}", ""])

        lines.extend(["## 4. 视觉提示词", ""])
        for item in visual.get("visual_prompts", []):
            lines.extend([f"### {item['scene']}", "", item["prompt"], ""])

        lines.extend(["## 5. 质量审查", "", f"综合评分：{review.get('score', 'N/A')}/100", ""])
        for check in review.get("checks", []):
            lines.append(f"- [{check['level']}] {check['issue']}：{check['suggestion']}")
        lines.extend(["", "## 6. 审查建议", "", review.get("recommendation", "")])
        return "\n".join(lines).strip() + "\n"

    def run(self, state: Dict[str, Any]) -> AgentResult:
        out_dir = Path(state.get("output_dir", "outputs"))
        out_dir.mkdir(parents=True, exist_ok=True)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        base_name = f"agent_workflow_output_{timestamp}"
        md_path = out_dir / f"{base_name}.md"
        json_path = out_dir / f"{base_name}.json"

        markdown = self._render_markdown(state)
        md_path.write_text(markdown, encoding="utf-8")

        serializable_state = json.loads(json.dumps(state, ensure_ascii=False, default=str))
        json_path.write_text(json.dumps(serializable_state, ensure_ascii=False, indent=2), encoding="utf-8")

        return AgentResult(
            agent_name=self.name,
            summary="已完成结果归档。",
            data={
                "markdown_path": str(md_path),
                "json_path": str(json_path),
            },
            logs=[self.log("已保存 Markdown 与 JSON 文件")],
        )
