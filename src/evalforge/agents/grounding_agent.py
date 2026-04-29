from evalforge.models import EvalCase

class GroundingAgent:
    name = "GroundingAgent"

    def run(self, case: EvalCase) -> tuple[int, list[str], list[str]]:
        risks, suggestions = [], []
        evidence_tokens = [t for t in case.evidence.replace('，', ' ').replace('。', ' ').split() if len(t) >= 2]
        used = sum(1 for t in evidence_tokens if t in case.response)
        ratio = used / max(len(evidence_tokens), 1)
        score = int(60 + 40 * min(ratio, 1))
        overclaim_words = ["百分百", "保证", "所有", "行业", "99.9%", "多家大厂", "500 万"]
        if any(w in case.response for w in overclaim_words):
            score -= 35
            risks.append("possible_overclaim_or_unsupported_metric")
            suggestions.append("删除无法证明的落地规模、准确率或绝对化承诺。")
        if "must_use_evidence" in case.constraints and ratio < 0.5:
            risks.append("weak_evidence_usage")
            suggestions.append("应明确引用或复述给定证据中的关键信息。")
        return max(0, min(100, score)), risks, suggestions
