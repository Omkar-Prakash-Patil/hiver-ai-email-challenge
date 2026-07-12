"""
One-Command End-to-End Pipeline Runner for Hiver AI Challenge.
Generates/loads dataset, runs AI response generator, computes multi-dimensional evaluation,
and exports full reports.
"""
import sys
from pathlib import Path
from rich.console import Console
from src.dataset.generator import DatasetManager
from src.generator.email_generator import EmailReplyGenerator
from src.evaluator.llm_judge import EvaluationEngine
from src.evaluator.reporter import EvaluationReporter

def run_full_pipeline():
    console = Console()
    console.print("\n[bold cyan][*] Starting Hiver AI Email Reply & Evaluation Pipeline...[/bold cyan]\n")

    # Step 1: Load/Initialize Dataset
    console.print("[bold blue]1. Loading & Validating Customer Support Email Dataset...[/bold blue]")
    dataset_mgr = DatasetManager()
    tickets = dataset_mgr.load_dataset()
    console.print(f"   Loaded [green]{len(tickets)}[/green] customer support tickets across diverse categories.\n")

    # Step 2: Generate AI Replies
    console.print("[bold blue]2. Generating Grounded AI Replies for Shared Inbox Tickets...[/bold blue]")
    generator = EmailReplyGenerator()
    results_pairs = []
    
    for idx, ticket in enumerate(tickets, 1):
        reply_data = generator.generate_reply(ticket)
        results_pairs.append((ticket, reply_data["reply_text"]))
        console.print(f"   [{idx}/{len(tickets)}] Ticket {ticket.ticket_id}: [cyan]{ticket.subject[:45]}...[/cyan] -> Generated via {reply_data['model_used']}")

    # Step 3: Run Evaluation Benchmark
    console.print("\n[bold blue]3. Running Comprehensive Multi-Dimension Quality Evaluation (HQI)...[/bold blue]")
    eval_engine = EvaluationEngine()
    report = eval_engine.evaluate_batch(results_pairs)

    # Step 4: Display & Save Reports
    reporter = EvaluationReporter(console=console)
    reporter.print_console_summary(report)

    json_path = reporter.export_json(report)
    html_path = reporter.export_html(report)
    console.print(f"[bold green][PASS] Evaluation JSON log saved to:[/bold green] {json_path}")
    console.print(f"[bold green][PASS] Standalone HTML Dashboard saved to:[/bold green] {html_path}\n")

if __name__ == "__main__":
    run_full_pipeline()
