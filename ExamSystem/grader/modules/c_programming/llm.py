# grader/modules/c_programming/llm.py

from langchain_ollama import OllamaLLM
from grader.modules.c_programming.refandfaiss import load_reference_chunks, build_or_load_faiss_index
from typing import List
from langchain.schema import Document
import torch

def generate_prompt(
    question: str,
    student_answer: str,
    model_answer: str,
    retrieved: List[Document],
    question_marks: int  # Add question_marks parameter
) -> str:
    context = "\n---\n".join([doc.page_content for doc in retrieved[:3]])

    mark_expectation = {
        1: "Brief code snippet or concept definition expected",
        2: "Simple program or basic algorithm implementation",
        3: "Working code with basic error handling",
        5: "Complete program with proper syntax and documentation",
        8: "Complex algorithm implementation with optimization",
        10: "Advanced program with multiple concepts and error cases"
    }.get(question_marks, "Complete program with documentation")

    return f"""You are an expert C programming examiner.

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
  * Documentation level needed
- Score must reflect the depth expected for the marks allocated
- short answers can earn full marks only for low-mark questions. 
- However, ALWAYS score from 0-10 based on these criteria:
  - 0-2: Non-working code, major syntax errors, or irrelevant implementation
  - 3-5: Working but inefficient code, minor syntax issues
  - 6-8: Correct implementation with good practices
  - 9-10: Optimal solution with excellent documentation
- Evaluate:
  * Code correctness and syntax
  * Algorithm efficiency
  * Error handling
  * Documentation quality
- Give specific feedback on code improvements
- Score must be from 0 to 10 regardless of question marks

Respond in this format only:
Score: <number>
Feedback: <your comment>
"""

device = torch.device("cuda:1" if torch.cuda.is_available() else "cpu")
# print(f"[INFO] Using device: {device}")
# print("[DEBUG] CUDA available:", torch.cuda.is_available())
# print("[DEBUG] Device count:", torch.cuda.device_count())
llm = OllamaLLM(model="deepseek-coder:6.7b", temperature=0.8, device="cuda:1")

def call_deepseek_llm(prompt: str) -> str:
    
    return llm.invoke(prompt)
