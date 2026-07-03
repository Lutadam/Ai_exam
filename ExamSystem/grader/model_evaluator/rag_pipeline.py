# ragpipeline.py
import logging
import re
from grader.model_evaluator.llm import generate_evaluation_prompt, gemma_llm
from grader.metrics import semantic_similarity, relevance, coherence, perplexity

logger = logging.getLogger(__name__)

def evaluate_llm_output(module_name, question, student_answer, model_answer, llm_result,question_marks: int):
    """
    Evaluates grading from LLM1–5 using LLM6.
    If student answer is empty, returns score 0 immediately.
    """
    # Handle empty student answer
    if not student_answer.strip():
        return {
            "needs_review": False,
            "score": 0,
            "feedback": "No answer provided. Please attempt the question to receive feedback."
        }

    # Generate prompt for LLM6
    prompt = generate_evaluation_prompt(module_name, question, student_answer, model_answer, llm_result,question_marks)

    try:
        response = gemma_llm.invoke(prompt)
    except Exception:
        logger.exception("LLM6 evaluation call failed for module=%s", module_name)
        return {
            "needs_review": True,
            "score": llm_result.get("score", 0),
            "feedback": llm_result.get("feedback", "") or "Automated review evaluator is unavailable; falling back to the initial grading.",
        }

    # Parse simple text output
    needs_review_match = re.search(r"Needs Review:\s*(True|False)", response, re.IGNORECASE)
    new_score_match = re.search(r"New Score:\s*(\d+(\.\d+)?)", response, re.IGNORECASE)
    new_feedback_match = re.search(r"New Feedback:\s*(.*)", response, re.IGNORECASE | re.DOTALL)

    if not needs_review_match:
        logger.warning("LLM6 response missing 'Needs Review' field; defaulting to True. Raw response: %r", response)
    if not new_score_match:
        logger.warning("LLM6 response missing 'New Score' field; falling back to previous score. Raw response: %r", response)
    if not new_feedback_match:
        logger.warning("LLM6 response missing 'New Feedback' field; falling back to previous feedback. Raw response: %r", response)

    needs_review = needs_review_match.group(1).lower() == "true" if needs_review_match else True
    new_score = float(new_score_match.group(1)) if new_score_match else llm_result.get("score", 0)
    new_feedback = new_feedback_match.group(1).strip() if new_feedback_match else llm_result.get("feedback", "")

    sim = semantic_similarity(student_answer, model_answer or "")
    rel = relevance(question, student_answer)
    coh = coherence(student_answer)
    ppl = perplexity(student_answer)

    return {
        "needs_review": needs_review,
        "score": new_score,
        "feedback": new_feedback,
        "semantic_similarity": sim,
        "relevance": rel,
        "coherence": coh,
        "perplexity": ppl
    }
