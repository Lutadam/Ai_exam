from langchain_ollama import OllamaLLM
from grader.modules.oop_java.refandfaiss import *
from typing import List
from langchain.schema import Document

# === RAG Prompt + CodeLLaMA / DeepSeek-Coder for Java OOP ===

def generate_prompt(
    question: str,
    student_answer: str,
    model_answer: str,
    retrieved: List[Document],
    question_marks: int  # Add question_marks parameter
) -> str:
    context = "\n---\n".join([doc.page_content for doc in retrieved[:3]])

    mark_expectation = {
        1: "Brief class definition or single OOP concept expected",
        2: "Simple class implementation with basic methods",
        3: "Working class with inheritance or interfaces",
        5: "Complete class hierarchy with proper encapsulation",
        8: "Complex OOP design with multiple inheritance/interfaces",
        10: "Advanced OOP implementation with design patterns"
    }.get(question_marks, "Complete OOP implementation with documentation")

    return f"""You are an expert **Java Object-Oriented Programming (OOP)** examiner.

Use the following reference material to help evaluate the student answer:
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
  * OOP concept complexity required
  * Implementation completeness
  * Design pattern usage needed
- Score must reflect the depth expected for the marks allocated
- short answers can earn full marks only for low-mark questions. 
- However, ALWAYS score from 0-10 based on these criteria:
  - 0-2: Poor OOP understanding, major syntax errors
  - 3-5: Basic OOP concepts, working but incomplete implementation
  - 6-8: Good OOP principles, proper inheritance/encapsulation
  - 9-10: Excellent OOP design, optimal pattern usage
- Evaluate:
  * OOP principles (inheritance, encapsulation, polymorphism)
  * Java syntax and best practices
  * Design patterns where applicable
  * Code organization and documentation
- Give specific feedback on OOP improvements
- Score must be from 0 to 10 regardless of question marks

Respond in this exact format:
Score: <number>
Feedback: <your comment>
"""

# Load this once when the module is imported
java_llm = OllamaLLM(model="codellama:13b", temperature=0.7)

def call_java_llm(prompt: str) -> str:
    return java_llm.invoke(prompt)
