"""Generic grading engine shared by every subject module.

Each subject (see grader/subjects/) supplies a SubjectConfig with its own
prompt template, LLM choice, and reference-data paths. This module owns
everything that used to be copy-pasted into every subject's
llm.py / rag_pipeline.py / refandfaiss.py / lang(g)raph.py: FAISS retrieval,
LangGraph retry wiring, LLM response parsing, and metric computation.
"""
from __future__ import annotations

import os
import re
import json
from dataclasses import dataclass, field
from typing import Callable, Dict, List, Optional, TypedDict

import faiss
import numpy as np
import torch
from langchain.schema import Document
from langchain_ollama import OllamaLLM
from langgraph.graph import StateGraph, END
from sentence_transformers import SentenceTransformer

from grader.metrics import semantic_similarity, relevance, coherence, perplexity

RETRY_LIMIT = 2

# One shared embedding model for every subject, instead of five separate
# in-memory copies of the same "all-MiniLM-L6-v2" checkpoint.
_device = "cuda" if torch.cuda.is_available() else "cpu"
_embed_model = SentenceTransformer("all-MiniLM-L6-v2", device=_device)
_ = _embed_model.encode(["warmup"], convert_to_numpy=True)  # forces off meta-tensor init


@dataclass
class SubjectConfig:
    key: str
    method_tag: str
    data_path: str
    index_path: str
    llm_model: str
    llm_temperature: float
    prompt_fn: Callable[[str, str, str, List[Document], int], str]
    llm_kwargs: dict = field(default_factory=dict)


def load_reference_chunks(data_path: str) -> List[Document]:
    with open(data_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return [
        Document(
            page_content=f"Question: {item['Question']}\nAnswer: {item['Model Answer']}",
            metadata={"question_id": item["Question ID"]},
        )
        for item in data
        if item.get("Model Answer")
    ]


def build_or_load_faiss_index(docs: List[Document], index_path: str):
    texts = [doc.page_content for doc in docs]
    embeddings = _embed_model.encode(texts, convert_to_numpy=True)

    if os.path.exists(index_path):
        print(f"[INFO] Loading existing FAISS index ({index_path}).")
        index = faiss.read_index(index_path)
    else:
        print(f"[INFO] Building new FAISS index ({index_path}).")
        os.makedirs(os.path.dirname(index_path), exist_ok=True)
        dim = embeddings.shape[1]
        index = faiss.IndexFlatL2(dim)
        index.add(np.array(embeddings))
        faiss.write_index(index, index_path)

    return index, embeddings


def _parse_score_and_feedback(response: str) -> tuple[float, str]:
    match = re.search(r"score[:=]?\s*(\d+(\.\d+)?)", response, re.IGNORECASE)
    score = float(match.group(1)) if match else 0.0
    lines = response.strip().split("\n")
    feedback_line = next((l for l in lines if l.lower().startswith("feedback")), "Feedback: No feedback.")
    feedback = feedback_line.split(":", 1)[1].strip()
    return score, feedback


class GraderModule:
    """Loads one subject's reference index + LLM once, then grades answers."""

    def __init__(self, config: SubjectConfig):
        self.config = config
        print(f"[INFO] Loading reference docs for {config.key}...")
        self.docs = load_reference_chunks(config.data_path)
        self.index, self.embeddings = build_or_load_faiss_index(self.docs, config.index_path)
        self.llm = OllamaLLM(model=config.llm_model, temperature=config.llm_temperature, **config.llm_kwargs)

    def grade(self, question_text: str, model_answer: str, student_answer: str, question_marks: int) -> Dict:
        config = self.config
        if not student_answer.strip():
            return {
                "score": 0.0,
                "feedback": "No answer provided. Please attempt the question to receive feedback.",
                "method": config.method_tag,
            }

        student_embedding = _embed_model.encode([student_answer])
        _, neighbors = self.index.search(np.array(student_embedding), k=3)
        retrieved = [self.docs[i] for i in neighbors[0]]

        prompt = config.prompt_fn(question_text, student_answer, model_answer, retrieved, question_marks)
        print(f"[INFO] Calling {config.llm_model} for {config.key}...")
        response = self.llm.invoke(prompt)

        score, feedback = _parse_score_and_feedback(response)

        return {
            "score": score,
            "feedback": feedback,
            "semantic_similarity": semantic_similarity(student_answer, model_answer or ""),
            "relevance": relevance(question_text, student_answer),
            "coherence": coherence(student_answer),
            "perplexity": perplexity(student_answer),
            "method": config.method_tag,
        }


class GraphState(TypedDict):
    question: str
    student_answer: str
    model_answer: str
    question_marks: Optional[int]
    score: Optional[float]
    feedback: Optional[str]
    method: Optional[str]
    semantic_similarity: Optional[float]
    relevance: Optional[float]
    coherence: Optional[float]
    perplexity: Optional[float]
    retry_count: int


def build_graph(config: SubjectConfig):
    """Builds the shared retry-on-low-score LangGraph for one subject:
    grade -> (retry while score < 3 and under the retry limit) -> grade -> end.
    """
    module = GraderModule(config)

    def grading_tool(state: GraphState) -> GraphState:
        question = state.get("question")
        student_answer = state.get("student_answer")
        model_answer = state.get("model_answer") or ""
        question_marks = state.get("question_marks")

        if not question:
            raise ValueError("Missing question or student answer in the state: " + str(state))

        result = module.grade(question, model_answer, student_answer, question_marks)

        return {
            **state,
            "score": result.get("score"),
            "feedback": result.get("feedback"),
            "method": result.get("method"),
            "semantic_similarity": result.get("semantic_similarity"),
            "relevance": result.get("relevance"),
            "coherence": result.get("coherence"),
            "perplexity": result.get("perplexity"),
        }

    def reflect(state: GraphState) -> str:
        score = state.get("score")
        retry = state.get("retry_count", 0)
        if score is None or (score < 3 and retry < RETRY_LIMIT):
            return "retry"
        return "end"

    def refine(state: GraphState) -> GraphState:
        return {**state, "retry_count": state.get("retry_count", 0) + 1}

    builder = StateGraph(GraphState)
    builder.add_node("grade", grading_tool)
    builder.add_node("refine", refine)
    builder.set_entry_point("grade")
    builder.add_conditional_edges("grade", reflect, {"retry": "refine", "end": END})
    builder.add_edge("refine", "grade")

    return builder.compile()
