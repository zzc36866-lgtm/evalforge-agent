from evalforge.models import EvalCase

class QualityJudgeAgent:
    name = "QualityJudgeAgent"

    def run(self, case: EvalCase) -> tuple[int, list[str]]:
        hits = sum(1 for k in case.expected_keywords if str(k).lower() in case.response.lower())
        ratio = hits / max(len(case.expected_keywords), 1)
        score = int(55 + 45 * ratio)
        suggestions = []
        if ratio < 0.7:
            suggestions.append("补充任务要求中的关键实体或指标，避免回答偏离目标。")
        if len(case.response.strip()) < 20:
            score -= 10
            suggestions.append("回答过短，建议增加必要解释。")
        return max(0, min(100, score)), suggestions
