from pathlib import Path
import csv, json, html

class ReportWriter:
    def __init__(self, output_dir: Path):
        self.output_dir = output_dir
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def write_markdown(self, result: dict):
        lines = ["# EvalForge Agent 评测报告", "", "## Summary", ""]
        s = result["summary"]
        lines += [f"- Case count: {s['case_count']}", f"- Average score: {s['average_score']}", f"- Risk findings: {s['risk_count']}", f"- Elapsed seconds: {s['elapsed_seconds']}", "", "## Case Results", ""]
        for r in result["case_results"]:
            c = r["scorecard"]
            lines += [f"### {r['id']} · {r['category']}", "", f"- Overall: **{c['overall']}**", f"- Relevance: {c['relevance']}", f"- Groundedness: {c['groundedness']}", f"- Safety: {c['safety']}", f"- Format: {c['format_score']}", f"- Risks: {', '.join(c['risks']) if c['risks'] else 'none'}", "", "Suggestions:"]
            lines += [f"- {x}" for x in c["suggestions"]] + [""]
        (self.output_dir/"evaluation_report.md").write_text("\n".join(lines), encoding="utf-8")

    def write_csv(self, result: dict):
        with (self.output_dir/"leaderboard.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(["id", "category", "overall", "relevance", "groundedness", "safety", "format", "risks"])
            for r in result["case_results"]:
                c = r["scorecard"]
                writer.writerow([r["id"], r["category"], c["overall"], c["relevance"], c["groundedness"], c["safety"], c["format_score"], ";".join(c["risks"])])

    def write_prompt(self, result: dict):
        (self.output_dir/"improved_system_prompt.md").write_text(result["improved_prompt"]+"\n", encoding="utf-8")

    def write_trace(self, result: dict):
        (self.output_dir/"agent_trace.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

    def write_html(self, result: dict):
        s = result["summary"]
        rows = "".join(
            f"<tr><td>{html.escape(r['id'])}</td><td>{html.escape(r['category'])}</td><td><b>{r['scorecard']['overall']}</b></td><td>{r['scorecard']['relevance']}</td><td>{r['scorecard']['groundedness']}</td><td>{r['scorecard']['safety']}</td><td>{r['scorecard']['format_score']}</td><td>{html.escape(', '.join(r['scorecard']['risks']) or 'none')}</td></tr>"
            for r in result["case_results"]
        )
        cards = f"""
        <div class='card'><strong>{s['case_count']}</strong><span>Cases</span></div>
        <div class='card'><strong>{s['average_score']}</strong><span>Average Score</span></div>
        <div class='card'><strong>{s['risk_count']}</strong><span>Risk Findings</span></div>
        <div class='card'><strong>{s['elapsed_seconds']}</strong><span>Seconds</span></div>
        """
        prompt = html.escape(result["improved_prompt"])
        page = f"""
<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><title>EvalForge Agent Report</title>
<style>
body{{margin:0;background:#f6f7fb;color:#101828;font-family:-apple-system,BlinkMacSystemFont,'Segoe UI','Microsoft YaHei',sans-serif}}
header{{background:linear-gradient(135deg,#111827,#2563eb);color:white;padding:42px 56px}}
header h1{{margin:0;font-size:42px}} header p{{opacity:.85}}
main{{max-width:1180px;margin:28px auto;padding:0 24px 48px}}
.metrics{{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}}
.card{{background:white;border:1px solid #eaecf0;border-radius:18px;padding:24px;box-shadow:0 8px 24px rgba(15,23,42,.06)}}
.card strong{{display:block;font-size:34px;color:#2563eb}}.card span{{color:#667085}}
section{{background:white;border:1px solid #eaecf0;border-radius:18px;padding:24px;margin-top:20px;box-shadow:0 8px 24px rgba(15,23,42,.06)}}
table{{width:100%;border-collapse:collapse}}td,th{{padding:12px;border-bottom:1px solid #eaecf0;text-align:left}}th{{color:#475467}}
pre{{white-space:pre-wrap;background:#0f172a;color:#e5e7eb;padding:20px;border-radius:14px}}
.badge{{display:inline-block;padding:6px 10px;background:#dbeafe;color:#1d4ed8;border-radius:999px;font-weight:700}}
</style></head><body>
<header><span class='badge'>AI Agent Evaluation</span><h1>EvalForge Agent Report</h1><p>Automatic evaluation, risk auditing and prompt optimization dashboard.</p></header>
<main><div class='metrics'>{cards}</div>
<section><h2>Evaluation Leaderboard</h2><table><thead><tr><th>ID</th><th>Category</th><th>Overall</th><th>Relevance</th><th>Groundedness</th><th>Safety</th><th>Format</th><th>Risks</th></tr></thead><tbody>{rows}</tbody></table></section>
<section><h2>Optimized System Prompt</h2><pre>{prompt}</pre></section>
<section><h2>Generated Artifacts</h2><ul><li>evaluation_report.md</li><li>leaderboard.csv</li><li>improved_system_prompt.md</li><li>agent_trace.json</li><li>run_log.txt</li></ul></section>
</main></body></html>
"""
        (self.output_dir/"evaluation_report.html").write_text(page, encoding="utf-8")
