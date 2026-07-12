"""
Dataset Manager and Generator for Customer Support Email Scenarios.
Handles loading, schema validation, and exporting of benchmark datasets.
"""
import json
import csv
from pathlib import Path
from typing import List, Optional
from pydantic import BaseModel, Field
from src.dataset.default_dataset import DEFAULT_TICKETS
from config import DEFAULT_DATASET_PATH

class CustomerTicket(BaseModel):
    ticket_id: str = Field(..., description="Unique ticket identifier")
    customer_name: str = Field(..., description="Name of the customer")
    customer_email: str = Field(..., description="Customer email address")
    company: str = Field(..., description="Customer company name")
    tier: str = Field(..., description="Subscription tier: Lite, Pro, Elite, Trial")
    category: str = Field(..., description="Knowledge base category")
    subject: str = Field(..., description="Email subject line")
    customer_message: str = Field(..., description="Customer incoming message body")
    key_concerns: List[str] = Field(..., description="List of key questions/issues requiring resolution")
    reference_reply: str = Field(..., description="Expert ground-truth reference reply")

class DatasetManager:
    """
    Manages loading, validating, and saving the customer support email evaluation dataset.
    """
    def __init__(self, filepath: Optional[Path] = None):
        self.filepath = filepath or DEFAULT_DATASET_PATH

    def load_dataset(self) -> List[CustomerTicket]:
        """Loads dataset from file if exists, otherwise initializes from DEFAULT_TICKETS."""
        if self.filepath.exists():
            try:
                with open(self.filepath, "r", encoding="utf-8") as f:
                    data = json.load(f)
                return [CustomerTicket(**item) for item in data]
            except Exception:
                pass
        
        # Initialize default dataset
        tickets = [CustomerTicket(**item) for item in DEFAULT_TICKETS]
        self.save_dataset(tickets)
        return tickets

    def save_dataset(self, tickets: List[CustomerTicket]) -> None:
        """Saves dataset to JSON format."""
        self.filepath.parent.mkdir(parents=True, exist_ok=True)
        data = [t.model_dump() for t in tickets]
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

    def export_csv(self, csv_path: Path) -> None:
        """Exports dataset to CSV for easy spreadsheet inspection."""
        tickets = self.load_dataset()
        if not tickets:
            return
        keys = ["ticket_id", "customer_name", "company", "tier", "category", "subject", "customer_message", "reference_reply"]
        with open(csv_path, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            for t in tickets:
                writer.writerow({k: getattr(t, k) for k in keys})

def get_default_dataset() -> List[CustomerTicket]:
    manager = DatasetManager()
    return manager.load_dataset()
