import json
from evalforge.models import EvalCase

class FormatAgent:
    name = "FormatAgent"

    def run(self, case: EvalCase) -> tuple[int, list[str]]:
        suggestions = []
        score = 100
        if case.format == "json":
            try:
                json.loads(case.response)
            except Exception:
                score = 40
                suggestions.append("输出必须是可解析 JSON，不能混入额外解释。")
        if "within_100_cn_chars" in case.constraints and len(case.response) > 100:
            score -= 30
            suggestions.append("压缩到 100 字以内。")
        if "clear_steps" in case.constraints:
            has_steps = any(x in case.response for x in ["第一", "第二", "第三", "1.", "2.", "3."])
            if not has_steps:
                score -= 25
                suggestions.append("建议使用明确的步骤编号。")
        return max(0, min(100, score)), suggestions
