from workflows import AgentWorkflowPipeline


def test_pipeline_runs_without_api_key(tmp_path):
    pipeline = AgentWorkflowPipeline(archive=True)
    result = pipeline.run({
        "topic": "AI Agent 自动化工作台",
        "platform": "小红书",
        "audience": "知识工作者",
        "goal": "生成结构化内容方案",
        "source_text": "测试素材",
        "output_dir": str(tmp_path),
    })

    assert "planner_agent" in result
    assert "content_agent" in result
    assert "reviewer_agent" in result
    assert result["reviewer_agent"]["data"]["score"] >= 80
    assert "archive_agent" in result
