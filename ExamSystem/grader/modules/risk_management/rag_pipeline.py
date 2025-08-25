from grader.modules.risk_management.llm import generate_prompt, call_llama_llm
from grader.modules.risk_management.refandfaiss import *
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
from typing import Dict
import re
from grader.metrics import semantic_similarity, relevance, coherence, perplexity

# === Master Function ===

print("[INFO] Loading reference docs...")
docs = load_reference_chunks()
index, embeddings, model = build_or_load_faiss_index(docs)

def grade_with_llama(question_text: str, model_answer: str, student_answer: str,question_marks: int) -> Dict:
    if not student_answer.strip():
        return {
            "score": 0.0,
            "feedback": "No answer provided. Please attempt the question to receive feedback.",
            "method": "llama-rag"
        }
    else:
        # Embed student answer
        student_embedding = model.encode([student_answer])
        D, I = index.search(np.array(student_embedding), k=3)
        retrieved = [docs[i] for i in I[0]]

        prompt = generate_prompt(question_text, student_answer, model_answer, retrieved, question_marks)
        print("[INFO] Calling llama LLM...")
        response = call_llama_llm(prompt)

        # Parse score + feedback
        match = re.search(r"score[:=]?\s*(\d+(\.\d+)?)", response.lower())
        score = float(match.group(1)) if match else 0.0
        lines = response.strip().split("\n")
        feedback_line = next((l for l in lines if l.lower().startswith("feedback")), "Feedback: No feedback.")
        feedback = feedback_line.split(":", 1)[1].strip()

        # Calculate metrics
        sim = semantic_similarity(student_answer, model_answer or "")
        rel = relevance(question_text, student_answer)
        coh = coherence(student_answer)
        ppl = perplexity(student_answer)

        return {
            "score": score,
            "feedback": feedback,
            "semantic_similarity": sim,
            "relevance": rel,
            "coherence": coh,
            "perplexity": ppl,
            "method": "llama-rag"
        }
