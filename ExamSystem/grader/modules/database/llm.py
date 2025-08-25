#llm.py
from langchain_ollama import OllamaLLM
from grader.modules.database.refandfaiss import load_reference_chunks, build_or_load_faiss_index
from typing import List
from langchain.schema import Document
# === RAG Prompt + Mistral LLM ===

def generate_prompt(
    question: str,
    student_answer: str,
    model_answer: str,
    retrieved: List[Document],
    question_marks: int  
) -> str:
    context = "\n---\n".join([doc.page_content for doc in retrieved[:3]])

    mark_expectation = {
        1: "Brief definition or single concept expected",
        2: "Short explanation with basic concept",
        3: "Clear explanation with key points",
        5: "Detailed explanation with examples",
        8: "Comprehensive answer with multiple concepts",
        10: "In-depth analysis with examples and relationships"
        }.get(question_marks, "Detailed explanation with examples")

    return f"""You are an expert DBMS examiner.

Use the reference below to help evaluate the answer:
{context}

This is a {question_marks}-mark question, indicating: {mark_expectation}
However, you must score it from 0-10 for standardization.

Evaluate the student's answer to the following question ONLY:

Question: {question}
Model Answer (if available): {model_answer or 'N/A'}

Student's Answer:
\"\"\"{student_answer}\"\"\"

Instructions:
- If the answer is blank or missing, assign a score of 0.
- Evaluate the response based on clarity, completeness, and correctness.
- Give helpful, specific feedback to help the student improve.
- Do NOT refer to unrelated topics like banking unless explicitly stated.
- strictness is key, but be fair and constructive.
-Consider this is a {question_marks}-mark question when judging depth required
-  However, ALWAYS score from 0 to 10 based on these criteria:
  - 0-2: Poor understanding, major errors, or irrelevant content 
  - 3-5: Basic understanding, some errors, or incomplete content
  - 6-8: Good understanding, minor errors, or mostly complete content
  - 9-10: Excellent understanding, no significant errors, fully addresses question
- Score must reflect the depth expected for the marks allocated
- short answers can earn full marks only for low-mark questions.
- Ensure the score reflects both correctness and completeness; full marks require a detailed answer matching the question's point value.
- Score must be from 0 to 10.

Respond in this exact format:
Score: <number>
Feedback: <your comment>
"""

llm = OllamaLLM(model="mistral:7b", temperature=0.8)
def call_mistral_llm(prompt: str) -> str:
    
    return llm.invoke(prompt)
