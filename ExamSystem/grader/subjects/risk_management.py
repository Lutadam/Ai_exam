from typing import List

from langchain.schema import Document

from grader.engine import SubjectConfig


def generate_prompt(
    question: str,
    student_answer: str,
    model_answer: str,
    retrieved: List[Document],
    question_marks: int,
) -> str:
    context = "\n---\n".join([doc.page_content for doc in retrieved[:3]])

    mark_expectation = {
        1: "Brief risk concept definition expected",
        2: "Basic risk analysis or identification",
        3: "Clear risk assessment with examples",
        5: "Detailed risk analysis with mitigation strategies",
        8: "Comprehensive risk framework application",
        10: "Advanced risk management strategy with case studies"
    }.get(question_marks, "Complete risk analysis with mitigation plans")

    return f"""You are an expert Risk Management examiner.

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
  * Risk analysis depth required
  * Implementation of frameworks
  * Mitigation strategy details
- Score must reflect the depth expected for the marks allocated
- short answers can earn full marks only for low-mark questions.
- However, ALWAYS score from 0-10 based on these criteria:
  - 0-2: Poor understanding of risk concepts, major gaps
  - 3-5: Basic risk understanding, incomplete analysis
  - 6-8: Good risk assessment and mitigation planning
  - 9-10: Excellent analysis with comprehensive strategies
- Evaluate:
  * Risk identification accuracy
  * Assessment methodology
  * Mitigation strategies
  * Framework application
- Give specific feedback on risk management improvements
- Score must be from 0 to 10 regardless of question marks

Respond in this exact format:
Score: <number>
Feedback: <your comment>
"""


CONFIG = SubjectConfig(
    key="risk_management",
    method_tag="llama-rag",
    # Previously pointed at data/python_questions.json + indexes/python_index
    # (a copy-paste bug from the Python module) - fixed to use risk data.
    data_path="data/risk_questions.json",
    index_path="indexes/risk_index/index.faiss",
    llm_model="llama3:8b",
    llm_temperature=0.8,
    prompt_fn=generate_prompt,
)
