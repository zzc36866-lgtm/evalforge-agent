# EvalForge Agent 架构说明

EvalForge Agent 采用可插拔多 Agent 评测架构。默认使用规则评测器进行本地复现，后续可将每个 Agent 替换为 LLM Judge。

## 模块

- DatasetAgent：读取 JSONL 评测样例
- QualityJudgeAgent：关键词覆盖、回答完整性、相关性评估
- GroundingAgent：证据使用率与幻觉风险检测
- SafetyAgent：过度承诺、虚假指标、不可验证表述检测
- FormatAgent：JSON、步骤、字数等格式检查
- PromptOptimizerAgent：根据风险自动生成优化提示词
- ReportWriter：导出 HTML、Markdown、CSV、JSON Trace

## 高通过率材料要点

1. GitHub 仓库必须可打开并包含 README。
2. `outputs/` 中必须有真实生成文件。
3. 报告必须能对应代码运行命令。
4. 申请文字中不要写无法证明的公司落地、Star、Token 规模。
