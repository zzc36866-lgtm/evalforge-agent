from __future__ import annotations
import argparse, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))
from evalforge.orchestrator import EvalForgeOrchestrator
from evalforge.report_writer import ReportWriter

def parse_args():
    p = argparse.ArgumentParser(description="EvalForge Agent CLI")
    p.add_argument("--cases", required=True, help="Path to JSONL evaluation cases")
    p.add_argument("--output", default="outputs", help="Output directory")
    p.add_argument("--html", action="store_true", help="Generate HTML report")
    return p.parse_args()

def main():
    args = parse_args()
    out = Path(args.output)
    out.mkdir(parents=True, exist_ok=True)
    logs = []
    def log(msg):
        print(msg); logs.append(msg)
    log("[INFO] Starting EvalForge Agent workflow")
    log(f"[INFO] Loading cases from {args.cases}")
    orchestrator = EvalForgeOrchestrator()
    result = orchestrator.run(Path(args.cases))
    writer = ReportWriter(out)
    writer.write_markdown(result)
    writer.write_csv(result)
    writer.write_prompt(result)
    writer.write_trace(result)
    if args.html:
        writer.write_html(result)
    log(f"[INFO] Cases evaluated: {len(result['case_results'])}")
    log(f"[INFO] Average score: {result['summary']['average_score']}")
    log(f"[INFO] Risk findings: {result['summary']['risk_count']}")
    log("[DONE] evaluation_report.md exported")
    if args.html:
        log("[DONE] evaluation_report.html exported")
    log("[DONE] leaderboard.csv exported")
    log("[DONE] improved_system_prompt.md exported")
    log("[DONE] agent_trace.json exported")
    log("[DONE] EvalForge Agent completed successfully")
    (out / "run_log.txt").write_text("\n".join(logs) + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
