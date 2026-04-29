from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from evalforge.orchestrator import EvalForgeOrchestrator

def test_evalforge_runs_cases():
    result = EvalForgeOrchestrator().run(ROOT / "data" / "eval_cases.jsonl")
    assert result["summary"]["case_count"] == 5
    assert result["summary"]["average_score"] > 0
    assert len(result["case_results"]) == 5
