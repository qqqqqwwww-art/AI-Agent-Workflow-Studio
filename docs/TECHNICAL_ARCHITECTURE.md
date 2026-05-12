# 技术架构说明

## 1. 架构层级

本项目采用四层架构：

1. 输入层：接收主题、平台、受众、目标和原始素材；
2. Agent 层：由多个功能 Agent 组成，每个 Agent 负责一个明确任务；
3. 工作流编排层：按顺序调用各 Agent，并维护共享状态；
4. 输出层：生成 Markdown、JSON 和可视化页面。

## 2. 多 Agent 设计

| Agent | 职责 | 输出 |
|---|---|---|
| PlannerAgent | 任务规划和流程拆解 | 执行步骤、交付物清单 |
| ResearchAgent | 素材整理和关键词提取 | 关键词、洞察、素材摘要 |
| ContentAgent | 正文和内容结构生成 | 开头、正文模块、结尾建议 |
| VisualAgent | 视觉方案和提示词生成 | 封面图、流程图、界面图提示词 |
| TitleAgent | 标题和开头钩子优化 | 多风格标题、开头钩子 |
| ReviewerAgent | 输出质量审查 | 分数、问题、建议 |
| ArchiveAgent | 结果归档 | Markdown、JSON 文件 |

## 3. 技术特点

- 所有 Agent 使用统一的 `AgentResult` 输出结构；
- 工作流通过 `AgentWorkflowPipeline` 串联执行；
- 当前默认本地规则模式，保证无 API Key 也能运行；
- 保留 LLM Provider 适配层，方便后续接入真实大模型；
- 输出结果同时保存为 Markdown 和 JSON，便于展示和二次开发。

## 4. 可扩展模块

- Web Search Agent：联网检索和资料引用；
- File Reader Agent：读取 PDF、Word、Excel、本地知识库；
- Memory Agent：保存用户偏好和历史任务；
- Publisher Agent：对接平台草稿箱或自动发布接口；
- Team Agent：支持多人协作和任务分配。
