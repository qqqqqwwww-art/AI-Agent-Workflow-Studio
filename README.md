# AI Agent Workflow Studio

面向知识工作与内容生产场景的多 Agent 自动化工作台原型。

本项目不是简单的“AI 写文案”，而是将一个复杂任务拆解为多个可协同执行的智能体：任务规划、资料整理、内容生成、视觉策划、标题优化、质量审查和结果归档。系统支持命令行运行、Streamlit 可视化界面、Prompt 模板库、示例输出和证明材料，适合作为 AI Agent 项目原型进行展示或提交。

## 1. 项目定位

个人创作者、学生、小团队在做内容生产和知识整理时，通常会遇到以下问题：

- 需要反复输入 Prompt，流程不稳定；
- 资料整理、内容生成、标题优化、视觉方案设计互相割裂；
- 输出风格不统一，结果难复用；
- 人工校对成本高，容易出现逻辑重复、结构混乱、平台不适配等问题。

本项目通过多 Agent 协作，将 AI 能力嵌入完整工作流，实现从“单点生成”到“流程自动化”的升级。

## 2. 核心流程

```text
用户输入主题/素材
      ↓
任务规划 Agent：识别目标、受众、平台、交付物
      ↓
资料整理 Agent：提取关键词、核心观点、可用素材
      ↓
内容生成 Agent：生成正文、脚本或结构化方案
      ↓
视觉设计 Agent：生成海报/配图/分镜提示词
      ↓
标题优化 Agent：生成多风格标题和钩子
      ↓
质量审查 Agent：检查逻辑、风格、完整度和风险点
      ↓
结果归档 Agent：输出 Markdown + JSON，方便后续复用
```

## 3. 功能特点

- 多 Agent 模块化设计，职责清晰；
- 支持本地规则模式，无需 API Key 即可运行演示；
- 支持后续接入真实大模型接口；
- 支持命令行和 Web UI 两种运行方式；
- 自动生成结构化交付物，包括标题、正文、视觉提示词、审查意见和归档文件；
- 内置项目提交文案和证明材料说明，便于快速提交。

## 4. 快速开始

### 4.1 安装依赖

```bash
pip install -r requirements.txt
```

### 4.2 命令行运行

```bash
python main.py --topic "用 AI 提升学习和内容创作效率" --platform "小红书" --audience "大学生和知识工作者"
```

运行后会在 `outputs/` 目录下生成 Markdown 和 JSON 结果。

### 4.3 启动 Web UI

```bash
streamlit run app.py
```

打开浏览器后输入主题、平台、受众和素材，即可运行完整工作流。

## 5. 项目结构

```text
AI-Agent-Workflow-Studio/
├── agents/                  # 多 Agent 模块
│   ├── planner.py            # 任务规划 Agent
│   ├── researcher.py         # 资料整理 Agent
│   ├── content.py            # 内容生成 Agent
│   ├── visual.py             # 视觉设计 Agent
│   ├── title.py              # 标题优化 Agent
│   ├── reviewer.py           # 质量审查 Agent
│   └── archive.py            # 结果归档 Agent
├── workflows/
│   └── pipeline.py           # 工作流编排
├── llm/
│   └── providers.py          # LLM 适配层，默认本地规则模式
├── prompts/                  # Prompt 模板库
├── docs/                     # 提交说明、流程图、证明材料指南
├── examples/                 # 输入样例
├── outputs/                  # 运行输出
├── app.py                    # Streamlit 可视化界面
├── main.py                   # 命令行入口
└── requirements.txt
```

## 6. 可提交材料

建议提交以下内容作为证明：

1. `docs/workflow_diagram.png`：多 Agent 工作流图；
2. `docs/project_structure.png`：项目结构截图风格图片；
3. `docs/sample_output_preview.png`：结果输出示例图；
4. GitHub 仓库链接或本项目 ZIP 包；
5. `outputs/sample_report.md`：示例输出；
6. `docs/SUBMISSION_TEXT.md`：可直接粘贴到申请表的项目说明。

## 7. 后续扩展方向

- 接入网页检索与本地文件读取；
- 接入真实 LLM API 进行高质量生成；
- 加入向量数据库和个人知识库；
- 加入任务队列，实现批量内容生成；
- 接入 Notion、飞书、GitHub、微信公众号、小红书草稿箱等外部工具；
- 加入团队协作和权限管理，扩展为轻量 SaaS 原型。
