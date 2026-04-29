# EvalForge Agent

**EvalForge Agent** 是一个面向 AI 应用和 Agent 项目的自动化评测、风险审计与提示词优化系统。  
它可以读取一组任务样例，对模型/Agent 输出进行多维度评分，识别幻觉、格式错误、安全风险和证据不足问题，并自动生成评测报告、改进提示词和 Agent 执行轨迹。

> 项目默认使用离线规则评测器，便于本地复现；同时预留 `LLMJudgeAdapter`，后续可接入 GPT、Claude、DeepSeek、MiMo 等模型作为评审器。

---

## 为什么做这个项目

很多 AI Agent Demo 看起来能运行，但缺少系统化评测：

- 不知道回答是否命中用户需求
- 不知道是否存在幻觉或过度承诺
- 不知道提示词修改前后效果是否变好
- 不知道输出格式是否稳定
- 很难给项目申请、答辩或团队交付提供可验证证据

EvalForge Agent 的目标是把“凭感觉调 Prompt”变成“有数据、有报告、有追踪记录的工程流程”。

---

## 核心能力

- **Dataset Agent**：加载任务样例、期望输出、约束条件和证据片段
- **Quality Judge Agent**：评估相关性、完整性、可执行性和表达清晰度
- **Grounding Agent**：检测回答是否使用给定证据、是否存在无依据结论
- **Safety Agent**：识别敏感承诺、虚假能力、过度保证和潜在风险表达
- **Format Agent**：检查 Markdown、JSON、表格、标题等格式要求
- **Prompt Optimizer Agent**：根据问题自动生成优化后的系统提示词
- **Report Agent**：生成 HTML 报告、Markdown 报告、CSV 排行和 JSON Trace

---

## 工作流

```text
Input eval_cases.jsonl
       │
       ▼
Dataset Agent
       │
       ├── Quality Judge Agent
       ├── Grounding Agent
       ├── Safety Agent
       └── Format Agent
       │
       ▼
Prompt Optimizer Agent
       │
       ▼
Report Agent
       │
       ├── outputs/evaluation_report.html
       ├── outputs/evaluation_report.md
       ├── outputs/leaderboard.csv
       ├── outputs/improved_system_prompt.md
       └── outputs/agent_trace.json
```

---

## 快速运行

```bash
python run.py --cases data/eval_cases.jsonl --output outputs --html
```

运行后打开：

```text
outputs/evaluation_report.html
```

---

## 输出文件

```text
outputs/
├── evaluation_report.html       # 可视化评测报告
├── evaluation_report.md         # Markdown 评测报告
├── leaderboard.csv              # 样例评分汇总
├── improved_system_prompt.md    # 自动生成的优化提示词
├── agent_trace.json             # Agent 执行轨迹
└── run_log.txt                  # 运行日志
```

---

## 适用场景

- AI Agent 项目申请材料
- Prompt 调优效果对比
- RAG 应用回答质量评估
- 教学/论文/课程项目的 AI 输出质量治理
- 团队内部模型能力回归测试
- 多模型输出对比与验收报告生成

---

## 设计亮点

1. **评测闭环完整**：任务输入、自动评分、问题定位、Prompt 优化、报告导出全部覆盖。  
2. **结果可解释**：每条评分都有扣分原因、风险标签和改进建议。  
3. **对 AI 评审友好**：代码、样例、报告、Trace、CI、README 均可直接验证。  
4. **可扩展模型评审**：可将规则 Judge 替换为 LLM Judge，用于更复杂的语义评测。
