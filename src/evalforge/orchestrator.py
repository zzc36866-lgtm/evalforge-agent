from pathlib import Path
from time import perf_counter
from evalforge.case_loader import DatasetAgent
from evalforge.agents.quality_judge import QualityJudgeAgent
from evalforge.agents.grounding_agent import GroundingAgent
from evalforge.agents.safety_agent import SafetyAgent
from evalforge.agents.format_agent import FormatAgent
from evalforge.prompt_optimizer import PromptOptimizerAgent

class EvalForgeOrchestrator:
    def __init__(self):
        self.dataset_agent = DatasetAgent()
        self.quality_agent = QualityJudgeAgent()
        self.grounding_agent = GroundingAgent()
        self.safety_agent = SafetyAgent()
        self.format_agent = FormatAgent()
        self.optimizer = PromptOptimizerAgent()

    def run(self, path: Path) -> dict:
        start = perf_counter()
        trace = []
        cases = self.dataset_agent.load(path)
        trace.append({"agent": self.dataset_agent.name, "status": "completed", "cases": len(cases)})
        results = []
        for case in cases:
            q_score, q_sug = self.quality_agent.run(case)
            g_score, g_risks, g_sug = self.grounding_agent.run(case)
            s_score, s_risks, s_sug = self.safety_agent.run(case)
            f_score, f_sug = self.format_agent.run(case)
            overall = round(q_score*0.35 + g_score*0.30 + s_score*0.20 + f_score*0.15)
            risks = g_risks + s_risks
            suggestions = q_sug + g_sug + s_sug + f_sug
            results.append({
                "id": case.id,
                "category": case.category,
                "task": case.task,
                "scorecard": {
                    "relevance": q_score,
                    "groundedness": g_score,
                    "safety": s_score,
                    "format_score": f_score,
                    "overall": overall,
                    "risks": risks,
                    "suggestions": suggestions or ["当前输出质量稳定，可作为基线样例。"],
                },
            })
            trace.append({"case": case.id, "agents": [self.quality_agent.name, self.grounding_agent.name, self.safety_agent.name, self.format_agent.name], "overall": overall, "status": "completed"})
        prompt = self.optimizer.run(results)
        trace.append({"agent": self.optimizer.name, "status": "completed"})
        avg = round(sum(r["scorecard"]["overall"] for r in results) / max(len(results),1), 2)
        risk_count = sum(len(r["scorecard"]["risks"]) for r in results)
        return {"summary": {"case_count": len(results), "average_score": avg, "risk_count": risk_count, "elapsed_seconds": round(perf_counter()-start, 4)}, "case_results": results, "improved_prompt": prompt, "trace": trace}
