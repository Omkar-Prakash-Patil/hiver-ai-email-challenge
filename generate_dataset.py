"""
Script to generate/export the Hiver customer support email dataset.
"""
from pathlib import Path
from rich.console import Console
from src.dataset.generator import DatasetManager
import config

def main():
    console = Console()
    console.print("[bold cyan]Generating Customer Support Email Dataset...[/bold cyan]")
    mgr = DatasetManager()
    tickets = mgr.load_dataset()
    console.print(f"[green][OK] Dataset validated and saved to:[/green] {config.DEFAULT_DATASET_PATH} ({len(tickets)} tickets)")
    
    csv_path = config.DATA_DIR / "customer_support_emails.csv"
    mgr.export_csv(csv_path)
    console.print(f"[green][OK] CSV export saved to:[/green] {csv_path}")

if __name__ == "__main__":
    main()
