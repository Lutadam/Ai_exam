# ragpipeline.py
import re
from grader.model_evaluator.llm import generate_evaluation_prompt, gemma_llm 
from grader.metrics import semantic_similarity, relevance, coherence, perplexity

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
    response = gemma_llm.invoke(prompt)

    # Parse simple text output
    needs_review_match = re.search(r"Needs Review:\s*(True|False)", response, re.IGNORECASE)
    new_score_match = re.search(r"New Score:\s*(\d+(\.\d+)?)", response, re.IGNORECASE)
    new_feedback_match = re.search(r"New Feedback:\s*(.*)", response, re.IGNORECASE | re.DOTALL)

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
