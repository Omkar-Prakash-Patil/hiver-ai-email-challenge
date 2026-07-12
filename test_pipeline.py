"""
Automated Test Suite for Hiver AI Email Challenge Pipeline.
Verifies dataset loading, reply generator, evaluation engine, and reporting output.
"""
import unittest
from pathlib import Path
from src.dataset.generator import DatasetManager
from src.generator.email_generator import EmailReplyGenerator
from src.evaluator.llm_judge import EvaluationEngine
from src.evaluator.reporter import EvaluationReporter

class TestHiverPipeline(unittest.TestCase):
    def setUp(self):
        self.mgr = DatasetManager()
        self.tickets = self.mgr.load_dataset()
        self.generator = EmailReplyGenerator()
        self.evaluator = EvaluationEngine()

    def test_dataset_loaded(self):
        self.assertGreaterEqual(len(self.tickets), 5)
        ticket = self.tickets[0]
        self.assertTrue(ticket.ticket_id.startswith("TICK-"))
        self.assertTrue(len(ticket.key_concerns) > 0)

    def test_reply_generator(self):
        ticket = self.tickets[0]
        res = self.generator.generate_reply(ticket)
        self.assertIn("reply_text", res)
        self.assertIn("model_used", res)
        self.assertTrue(len(res["reply_text"]) > 50)

    def test_evaluation_engine(self):
        ticket = self.tickets[0]
        reply_res = self.generator.generate_reply(ticket)
        eval_res = self.evaluator.evaluate_ticket(ticket, reply_res["reply_text"])
        self.assertGreaterEqual(eval_res.composite_score, 0.0)
        self.assertLessEqual(eval_res.composite_score, 100.0)
        self.assertIn("score", eval_res.faithfulness.model_dump())

    def test_batch_benchmark(self):
        pairs = [(t, self.generator.generate_reply(t)["reply_text"]) for t in self.tickets[:3]]
        report = self.evaluator.evaluate_batch(pairs)
        self.assertEqual(report.total_tickets, 3)
        self.assertGreaterEqual(report.mean_composite_score, 0.0)

if __name__ == "__main__":
    unittest.main()
