# llm.py
from langchain_ollama import OllamaLLM
import re

gemma_llm = OllamaLLM(model="gemma2:9b", temperature=0.2)

def generate_evaluation_prompt(module_name, question, student_answer, model_answer, llm_result, question_marks: int):
    """
    Generates the prompt for LLM6 evaluator.
    Uses the previous AI grading from llm_result.
    Considers question marks while maintaining 0-10 scoring.
    """
    previous_score = llm_result.get("score", 0)
    previous_feedback = llm_result.get("feedback", "No feedback provided.")

    mark_expectation = {
        1: "Brief answer or single concept expected",
        2: "Basic explanation with core concept",
        3: "Clear explanation with examples",
        5: "Detailed answer with multiple concepts",
        8: "Comprehensive analysis with relationships",
        10: "In-depth analysis with advanced concepts"
    }.get(question_marks, "Detailed explanation with examples")

    return f"""You are an expert grader reviewing the grading done by another AI.

Module: {module_name}
Question: {question} ({question_marks} marks)
Expected Level: {mark_expectation}
Student Answer: {student_answer}
Model Answer: {model_answer or 'N/A'}

Previous AI Grading:
Score: {previous_score}
Feedback: {previous_feedback}

Instructions:
- Consider this is a {question_marks}-mark question when judging depth required
- However, ALWAYS score from 0-10 for standardization where:
  - 0-2: Poor understanding, major errors
  - 3-5: Basic understanding, partial answer
  - 6-8: Good understanding, minor gaps
  - 9-10: Excellent understanding, complete answer
- Re-evaluate considering question weight but score 0-10
- Decide if human review needed (complex cases, unclear answers)
- Provide specific, constructive feedback

Respond in this exact format:
Needs Review: True or False
New Score: <number 0-10>
New Feedback: <text>
"""
def call_gemma_llm(prompt: str) -> str:
    return gemma_llm.invoke(prompt)

