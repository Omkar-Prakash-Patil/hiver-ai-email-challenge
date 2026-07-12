"""
Configuration settings for Hiver AI Email Challenge.
"""
import os
from pathlib import Path

# Base Paths
BASE_DIR = Path(__file__).parent.resolve()
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

DEFAULT_DATASET_PATH = DATA_DIR / "customer_support_emails.json"
DEFAULT_RESULTS_PATH = DATA_DIR / "evaluation_results.json"
DEFAULT_HTML_REPORT_PATH = DATA_DIR / "evaluation_report.html"

# AI Model Settings
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

DEFAULT_MODEL_NAME = os.getenv("HIVER_MODEL_NAME", "gpt-4o-mini")
USE_LOCAL_FALLBACK_IF_NO_KEY = True

# Evaluation Weights & Thresholds
# Hiver Quality Index weights
WEIGHTS = {
    "faithfulness": 0.30,      # Highest priority: No hallucinated policies or false promises
    "completeness": 0.25,      # Must address all customer inquiries
    "tone": 0.15,              # Empathy & professional brand voice
    "structure": 0.15,         # Proper structure, clarity, actionability
    "semantic_alignment": 0.15 # Alignment with expert human reference response
}

PASS_THRESHOLD = 80.0          # Minimum Hiver Quality Index score to pass review
