from __future__ import annotations

import json
import streamlit as st
from workflows import AgentWorkflowPipeline


st.set_page_config(
    page_title="AI Agent Workflow Studio",
    page_icon="🤖",
    layout="wide",
)

st.title("🤖 AI Agent Workflow Studio")
st.caption("面向知识工作与内容生产的多 Agent 自动化工作台原型")

with st.sidebar:
    st.header("任务输入")
    topic = st.text_input("主题", value="用 AI 提升学习和内容创作效率")
    platform = st.selectbox("目标平台", ["小红书", "公众号", "短视频", "PPT", "通用方案"], index=0)
    audience = st.text_input("目标受众", value="大学生、知识工作者、个人创作者")
    goal = st.text_area("任务目标", value="生成一份结构完整、可直接使用的内容方案")
    source_text = st.text_area("可选素材", value="", height=160)
    run_button = st.button("运行多 Agent 工作流", type="primary")

if run_button:
    task = {
        "topic": topic,
        "platform": platform,
        "audience": audience,
        "goal": goal,
        "source_text": source_text,
        "output_dir": "outputs",
    }
    pipeline = AgentWorkflowPipeline(archive=True)

    with st.spinner("多 Agent 正在协作执行..."):
        result = pipeline.run(task)

    st.success("工作流运行完成")

    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Agent 数量", "7")
    with col2:
        score = result.get("reviewer_agent", {}).get("data", {}).get("score", 0)
        st.metric("质量评分", f"{score}/100")
    with col3:
        st.metric("输出类型", "Markdown + JSON")

    tabs = st.tabs(["执行计划", "内容结果", "标题", "视觉提示词", "质量审查", "原始 JSON"])

    with tabs[0]:
        plan = result.get("planner_agent", {}).get("data", {}).get("plan", [])
        for item in plan:
            st.markdown(f"**{item['step']}. {item['name']}**  \n{item['action']}")

    with tabs[1]:
        content = result.get("content_agent", {}).get("data", {})
        st.markdown(content.get("opening", ""))
        for sec in content.get("sections", []):
            st.subheader(sec["title"])
            st.write(sec["content"])
        st.info(content.get("call_to_action", ""))

    with tabs[2]:
        titles = result.get("title_agent", {}).get("data", {}).get("titles", [])
        for i, title in enumerate(titles, 1):
            st.write(f"{i}. {title}")

    with tabs[3]:
        prompts = result.get("visual_agent", {}).get("data", {}).get("visual_prompts", [])
        for item in prompts:
            st.subheader(item["scene"])
            st.code(item["prompt"], language="text")

    with tabs[4]:
        review = result.get("reviewer_agent", {}).get("data", {})
        st.metric("综合评分", f"{review.get('score', 0)}/100")
        for check in review.get("checks", []):
            st.write(f"- **{check['level']}**：{check['issue']} → {check['suggestion']}")
        st.success(review.get("recommendation", ""))

    with tabs[5]:
        st.json(result)
else:
    st.info("请在左侧输入主题后，点击“运行多 Agent 工作流”。")
    st.image("docs/workflow_diagram.png", caption="多 Agent 工作流示意图")
