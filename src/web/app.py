"""
FastAPI Backend Server and Web Dashboard for Hiver AI Email Studio.
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from pathlib import Path
from typing import Optional

from src.dataset.generator import DatasetManager, CustomerTicket
from src.generator.email_generator import EmailReplyGenerator
from src.evaluator.llm_judge import EvaluationEngine
from src.evaluator.reporter import EvaluationReporter

app = FastAPI(title="Hiver AI Email Studio", version="1.0.0")

templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))
dataset_mgr = DatasetManager()
reply_gen = EmailReplyGenerator()
eval_engine = EvaluationEngine()
reporter = EvaluationReporter()

class ReplyEvalRequest(BaseModel):
    ai_reply: str

@app.get("/", response_class=HTMLResponse)
async def serve_dashboard(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/api/tickets")
async def get_tickets():
    return dataset_mgr.load_dataset()

@app.get("/api/tickets/{ticket_id}")
async def get_ticket(ticket_id: str):
    tickets = dataset_mgr.load_dataset()
    for t in tickets:
        if t.ticket_id == ticket_id:
            return t
    raise HTTPException(status_code=404, detail="Ticket not found")

@app.post("/api/generate/{ticket_id}")
async def generate_reply(ticket_id: str, tone: Optional[str] = None):
    tickets = dataset_mgr.load_dataset()
    ticket = next((t for t in tickets if t.ticket_id == ticket_id), None)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    reply_data = reply_gen.generate_reply(ticket, tone_instruction=tone)
    return reply_data

@app.post("/api/evaluate/{ticket_id}")
async def evaluate_reply(ticket_id: str, payload: ReplyEvalRequest):
    tickets = dataset_mgr.load_dataset()
    ticket = next((t for t in tickets if t.ticket_id == ticket_id), None)
    if not ticket:
        raise HTTPException(status_code=404, detail="Ticket not found")
    
    res = eval_engine.evaluate_ticket(ticket, payload.ai_reply)
    return res

@app.post("/api/benchmark")
async def run_benchmark():
    tickets = dataset_mgr.load_dataset()
    pairs = []
    for t in tickets:
        reply_data = reply_gen.generate_reply(t)
        pairs.append((t, reply_data["reply_text"]))
    
    report = eval_engine.evaluate_batch(pairs)
    # Automatically export JSON and HTML reports
    reporter.export_json(report)
    reporter.export_html(report)
    return report
