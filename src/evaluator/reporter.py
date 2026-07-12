"""
Reporter module for formatting evaluation results into CLI Rich tables, JSON logs, and HTML reports.
"""
import json
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from src.evaluator.metrics import AggregateBenchmarkReport
import config

HTML_REPORT_TEMPLATE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Hiver AI Email Challenge — Evaluation Benchmark Report</title>
    <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-primary: #0a0e17;
            --bg-card: #131a2a;
            --bg-glass: rgba(19, 26, 42, 0.75);
            --border-color: rgba(255, 255, 255, 0.08);
            --accent-blue: #3b82f6;
            --accent-purple: #8b5cf6;
            --success-green: #10b981;
            --warning-amber: #f59e0b;
            --danger-red: #ef4444;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; }
        body {
            background-color: var(--bg-primary);
            color: var(--text-primary);
            font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
            line-height: 1.6;
            padding: 40px 20px;
        }
        .container { max-width: 1240px; margin: 0 auto; }
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 36px;
            padding-bottom: 24px;
            border-bottom: 1px solid var(--border-color);
        }
        .title-group h1 {
            font-size: 32px;
            font-weight: 700;
            background: linear-gradient(135deg, #60a5fa, #c084fc);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }
        .title-group p { color: var(--text-secondary); font-size: 15px; margin-top: 4px; }
        
        .metrics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        .metric-card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            padding: 24px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.3);
            text-align: center;
            transition: transform 0.2s ease;
        }
        .metric-card:hover { transform: translateY(-3px); }
        .metric-card .label { font-size: 13px; text-transform: uppercase; letter-spacing: 0.05em; color: var(--text-secondary); }
        .metric-card .value { font-size: 36px; font-weight: 700; margin-top: 8px; color: var(--text-primary); }
        .metric-card .value.green { color: var(--success-green); }
        .metric-card .value.blue { color: var(--accent-blue); }
        
        .section-title {
            font-size: 22px;
            font-weight: 600;
            margin: 32px 0 20px 0;
            color: var(--text-primary);
        }

        .ticket-list { display: flex; flex-direction: column; gap: 24px; }
        .ticket-card {
            background: var(--bg-card);
            border: 1px solid var(--border-color);
            border-radius: 16px;
            overflow: hidden;
            box-shadow: 0 8px 20px rgba(0,0,0,0.25);
        }
        .ticket-header {
            padding: 20px 24px;
            background: rgba(255,255,255,0.02);
            display: flex;
            justify-content: space-between;
            align-items: center;
            border-bottom: 1px solid var(--border-color);
        }
        .ticket-meta h3 { font-size: 18px; font-weight: 600; color: #60a5fa; }
        .ticket-meta p { font-size: 14px; color: var(--text-secondary); margin-top: 2px; }
        .badge {
            padding: 6px 14px;
            border-radius: 30px;
            font-size: 13px;
            font-weight: 600;
            display: inline-block;
        }
        .badge.pass { background: rgba(16, 185, 129, 0.15); color: var(--success-green); border: 1px solid rgba(16, 185, 129, 0.3); }
        .badge.fail { background: rgba(239, 68, 68, 0.15); color: var(--danger-red); border: 1px solid rgba(239, 68, 68, 0.3); }

        .ticket-body {
            padding: 24px;
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 24px;
        }
        @media (max-width: 900px) { .ticket-body { grid-template-columns: 1fr; } }

        .reply-box {
            background: rgba(0,0,0,0.25);
            border: 1px solid var(--border-color);
            border-radius: 12px;
            padding: 18px;
        }
        .reply-box h4 {
            font-size: 13px;
            text-transform: uppercase;
            color: var(--text-secondary);
            letter-spacing: 0.05em;
            margin-bottom: 12px;
        }
        .reply-text {
            font-family: 'JetBrains Mono', monospace;
            font-size: 13.5px;
            line-height: 1.6;
            white-space: pre-wrap;
            color: #e2e8f0;
        }

        .scores-panel {
            grid-column: 1 / -1;
            padding: 16px 24px;
            background: rgba(255,255,255,0.015);
            border-top: 1px solid var(--border-color);
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 16px;
        }
        .score-pill {
            display: flex;
            flex-direction: column;
            gap: 4px;
        }
        .score-pill .name { font-size: 12px; color: var(--text-secondary); text-transform: uppercase; }
        .score-pill .num { font-size: 16px; font-weight: 600; color: #60a5fa; }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <div class="title-group">
                <h1>Hiver AI Response Benchmark</h1>
                <p>Comprehensive Multi-Dimension Evaluation Report • Hiver Quality Index (HQI)</p>
            </div>
            <div>
                <span class="badge pass">Pass Rate: {{ report.pass_rate }}%</span>
            </div>
        </header>

        <div class="metrics-grid">
            <div class="metric-card">
                <div class="label">Total Tickets Evaluated</div>
                <div class="value">{{ report.total_tickets }}</div>
            </div>
            <div class="metric-card">
                <div class="label">Passed Tickets (>= 80 HQI)</div>
                <div class="value green">{{ report.passed_tickets }}</div>
            </div>
            <div class="metric-card">
                <div class="label">Mean Quality Index</div>
                <div class="value blue">{{ report.mean_composite_score }}</div>
            </div>
            <div class="metric-card">
                <div class="label">Faithfulness Score</div>
                <div class="value">{{ report.dimension_averages.faithfulness }}</div>
            </div>
            <div class="metric-card">
                <div class="label">Completeness Score</div>
                <div class="value">{{ report.dimension_averages.completeness }}</div>
            </div>
        </div>

        <h2 class="section-title">Detailed Ticket Evaluations</h2>
        <div class="ticket-list">
            {% for ticket in report.results %}
            <div class="ticket-card">
                <div class="ticket-header">
                    <div class="ticket-meta">
                        <h3>{{ ticket.ticket_id }} • {{ ticket.subject }}</h3>
                        <p>Customer: {{ ticket.customer_name }} | Composite HQI: <strong>{{ ticket.composite_score }}/100</strong></p>
                    </div>
                    <div>
                        {% if ticket.passed %}
                        <span class="badge pass">PASS</span>
                        {% else %}
                        <span class="badge fail">NEEDS REVIEW</span>
                        {% endif %}
                    </div>
                </div>
                <div class="ticket-body">
                    <div class="reply-box">
                        <h4>AI Generated Response</h4>
                        <div class="reply-text">{{ ticket.ai_reply }}</div>
                    </div>
                    <div class="reply-box">
                        <h4>Expert Ground-Truth Reference Reply</h4>
                        <div class="reply-text">{{ ticket.reference_reply }}</div>
                    </div>
                </div>
                <div class="scores-panel">
                    <div class="score-pill">
                        <span class="name">Faithfulness (30%)</span>
                        <span class="num">{{ ticket.faithfulness.score }}</span>
                    </div>
                    <div class="score-pill">
                        <span class="name">Completeness (25%)</span>
                        <span class="num">{{ ticket.completeness.score }}</span>
                    </div>
                    <div class="score-pill">
                        <span class="name">Tone & Empathy (15%)</span>
                        <span class="num">{{ ticket.tone.score }}</span>
                    </div>
                    <div class="score-pill">
                        <span class="name">Structure (15%)</span>
                        <span class="num">{{ ticket.structure.score }}</span>
                    </div>
                    <div class="score-pill">
                        <span class="name">Semantic Align (15%)</span>
                        <span class="num">{{ ticket.semantic_alignment.score }}</span>
                    </div>
                </div>
            </div>
            {% endfor %}
        </div>
    </div>
</body>
</html>
"""

class EvaluationReporter:
    """
    Formats and outputs benchmark reports to console, JSON, and HTML.
    """
    def __init__(self, console: Console = None):
        self.console = console or Console()

    def print_console_summary(self, report: AggregateBenchmarkReport) -> None:
        """Prints rich formatted console table summary."""
        self.console.print("\n")
        self.console.print(Panel.fit(
            f"[bold cyan]Hiver AI Email Evaluation Benchmark[/bold cyan]\n"
            f"Total Scenarios: [yellow]{report.total_tickets}[/yellow] | "
            f"Passed: [green]{report.passed_tickets}[/green] ({report.pass_rate}%) | "
            f"Mean HQI: [bold blue]{report.mean_composite_score}/100[/bold blue]",
            title="Benchmark Executive Summary",
            border_style="cyan"
        ))

        table = Table(title="Per-Ticket Evaluation Breakdown", show_lines=True)
        table.add_column("Ticket ID", style="cyan", justify="center")
        table.add_column("Customer Subject", style="white")
        table.add_column("Faith.", justify="right")
        table.add_column("Comp.", justify="right")
        table.add_column("Tone", justify="right")
        table.add_column("Struct.", justify="right")
        table.add_column("Align.", justify="right")
        table.add_column("HQI Score", justify="right", style="bold")
        table.add_column("Status", justify="center")

        for res in report.results:
            status = "[bold green]PASS[/bold green]" if res.passed else "[bold red]FAIL[/bold red]"
            table.add_row(
                res.ticket_id,
                res.subject[:42] + ("..." if len(res.subject) > 42 else ""),
                str(res.faithfulness.score),
                str(res.completeness.score),
                str(res.tone.score),
                str(res.structure.score),
                str(res.semantic_alignment.score),
                f"{res.composite_score}/100",
                status
            )

        self.console.print(table)
        self.console.print("\n")

    def export_json(self, report: AggregateBenchmarkReport, filepath: Path = None) -> Path:
        """Exports full benchmark report to JSON."""
        target = filepath or config.DEFAULT_RESULTS_PATH
        target.parent.mkdir(parents=True, exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(report.model_dump_json(indent=2))
        return target

    def export_html(self, report: AggregateBenchmarkReport, filepath: Path = None) -> Path:
        """Generates standalone self-contained HTML report."""
        from jinja2 import Template
        target = filepath or config.DEFAULT_HTML_REPORT_PATH
        target.parent.mkdir(parents=True, exist_ok=True)
        
        tpl = Template(HTML_REPORT_TEMPLATE)
        rendered = tpl.render(report=report)
        
        with open(target, "w", encoding="utf-8") as f:
            f.write(rendered)
        return target
