"""Smoke-test the full two-LLM grading pipeline (first-pass grader + Gemma judge)
for one subject. Run directly: `uv run python tests/test2llm.py`
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from grader.model_router import route_model
from tests.grading_helpers import run_two_stage

MODULE_NAME = "Database Module"

SAMPLES = [
    {
        "question": "What is 1NF?",
        "student_answer": " first normalisation form",
        "model_answer": "1NF is the first normal form in database normalization, which requires that all entries in a column are atomic and that each column contains only one value.",
        "question_marks": 8
    },
    {
        "question": "Explain the difference between primary key and foreign key.",
        "student_answer": "A primary key uniquely identifies a record, while a foreign key links to a primary key in another table.",
        "model_answer": "A primary key is a unique identifier for each record in a table, ensuring no two rows have the same value. A foreign key is a field (or collection of fields) in one table that uniquely identifies a row of another table, establishing a relationship between the two tables.",
        "question_marks": 6
    },
]

if __name__ == "__main__":
    graph = route_model(MODULE_NAME)
    run_two_stage(MODULE_NAME, graph, SAMPLES)
