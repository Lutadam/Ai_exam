from langchain_ollama import OllamaLLM
from grader.modules.python_programming.refandfaiss import load_reference_chunks, build_or_load_faiss_index
from typing import List
from langchain.schema import Document

# === RAG Prompt + DeepSeek-Coder ===

def generate_prompt(
    question: str,
    student_answer: str,
    model_answer: str,
    retrieved: List[Document],
    question_marks: int  # Add question_marks parameter
) -> str:
    context = "\n---\n".join([doc.page_content for doc in retrieved[:3]])

    mark_expectation = {
        1: "Brief code snippet or basic Python concept expected",
        2: "Simple function or basic algorithm implementation",
        3: "Working code with basic error handling",
        5: "Complete program with proper Pythonic practices",
        8: "Complex algorithm with efficiency considerations",
        10: "Advanced implementation with multiple Python concepts"
    }.get(question_marks, "Complete Python implementation with documentation")

    return f"""You are an expert Python programming examiner.

Use the reference below to help evaluate the answer:
{context}

This is a {question_marks}-mark question, indicating: {mark_expectation}
However, you must score it from 0-10 for standardization.

Question: {question}
Model Answer (if available): {model_answer or 'N/A'}

Student's Answer:
\"\"\"{student_answer}\"\"\"

Instructions:
- If the answer is blank or missing, assign a score of 0.
- Consider this is a {question_marks}-mark question when judging:
  * Code complexity required
  * Implementation completeness
  * Pythonic practices needed
- Score must reflect the depth expected for the marks allocated
- short answers can earn full marks only for low-mark questions. 
- However, ALWAYS score from 0-10 based on these criteria:
  - 0-2: Non-working code, major logic errors
  - 3-5: Working but non-Pythonic code, basic implementation
  - 6-8: Good Pythonic practices, efficient implementation
  - 9-10: Excellent code quality, optimal Python solutions
- Evaluate:
  * Python best practices
  * Code efficiency and readability
  * Error handling
  * Documentation quality
- Give specific feedback on Python improvements
- Score must be from 0 to 10 regardless of question marks

Respond in this exact format:
Score: <number>
Feedback: <your comment>
"""
llm = OllamaLLM(model="deepseek-coder:6.7b", temperature=0.7)

def call_deepseek_llm(prompt: str) -> str:
    
    return llm.invoke(prompt)
