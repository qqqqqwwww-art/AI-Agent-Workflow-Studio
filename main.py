from __future__ import annotations

import argparse
from pathlib import Path
from workflows import AgentWorkflowPipeline


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AI Agent Workflow Studio CLI")
    parser.add_argument("--topic", required=True, help="输入主题，例如：用 AI 提升学习和内容创作效率")
    parser.add_argument("--platform", default="小红书", help="目标平台，例如：小红书、公众号、短视频、PPT")
    parser.add_argument("--audience", default="知识工作者、学生、个人创作者", help="目标受众")
    parser.add_argument("--goal", default="生成一份结构完整、可直接使用的内容方案", help="任务目标")
    parser.add_argument("--source-text", default="", help="可选：输入原始素材")
    parser.add_argument("--output-dir", default="outputs", help="输出目录")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    Path(args.output_dir).mkdir(parents=True, exist_ok=True)
    task = {
        "topic": args.topic,
        "platform": args.platform,
        "audience": args.audience,
        "goal": args.goal,
        "source_text": args.source_text,
        "output_dir": args.output_dir,
    }
    pipeline = AgentWorkflowPipeline(archive=True)
    result = pipeline.run(task)
    archive = result.get("archive_agent", {}).get("data", {})
    print("\n✅ 工作流运行完成")
    print(f"Markdown 输出：{archive.get('markdown_path')}")
    print(f"JSON 输出：{archive.get('json_path')}")
    print("\n执行日志：")
    for log in result.get("execution_trace", []):
        print("-", log)


if __name__ == "__main__":
    main()
