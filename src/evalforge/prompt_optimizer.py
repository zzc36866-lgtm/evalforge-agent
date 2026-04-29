class PromptOptimizerAgent:
    name = "PromptOptimizerAgent"

    def run(self, case_results: list[dict]) -> str:
        risk_types = []
        for r in case_results:
            risk_types.extend(r["scorecard"]["risks"])
        risk_text = ", ".join(sorted(set(risk_types))) or "none"
        return f"""
# Improved System Prompt

你是一个严谨的 AI Agent 评测与项目材料助手。回答时必须遵守：

1. 优先基于用户提供的证据、代码、日志和报告，不编造 Star、Fork、企业落地、准确率或 Token 规模。
2. 对项目成果使用可验证表达，例如“已生成 HTML 报告”“已提供 GitHub 仓库”“可本地运行 Demo”。
3. 涉及申请材料时，突出 Agent 工作流、输入输出闭环、评测指标、执行轨迹和可复现性。
4. 当证据不足时，明确说明“当前只能证明本地 Demo 和输出文件”，不要做绝对化承诺。
5. 输出尽量结构化，包含项目痛点、Agent 流程、核心产出、证明材料四部分。

当前评测发现的主要风险类型：{risk_text}
""".strip()
