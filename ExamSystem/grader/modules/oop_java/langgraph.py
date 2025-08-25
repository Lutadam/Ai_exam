from langgraph.graph import StateGraph, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from typing import TypedDict, Optional

from grader.modules.oop_java.rag_pipeline import grade_with_java_llm  # adapted import

# Define state class
class GraphState(TypedDict):
    question: str
    student_answer: str
    model_answer: str
    score: Optional[float]
    feedback: Optional[str]
    semantic_similarity: Optional[float]
    relevance: Optional[float]
    coherence: Optional[float]
    perplexity: Optional[float]
    retry_count: int

# === ToolNode logic using grade_with_java_llm ===
def grading_tool(state: GraphState) -> GraphState:
    question = state.get('question')
    student_answer = state.get('student_answer')
    model_answer = state.get('model_answer') or ""
    question_marks = state.get('question_marks')

    if not question:
        raise ValueError("Missing question or student answer in the state: " + str(state))

    result = grade_with_java_llm(question, model_answer, student_answer,question_marks)

    return {
        **state,
        "score": result.get("score"),
        "feedback": result.get("feedback"),
        "method": result.get("method", "java-rag"),
        "semantic_similarity": result.get("semantic_similarity"),
        "relevance": result.get("relevance"),
        "coherence": result.get("coherence"),
        "perplexity": result.get("perplexity"),
    }

# === Retry logic ===
RETRY_LIMIT = 2

def reflect(state: GraphState) -> str:
    score = state.get("score")
    retry = state.get("retry_count", 0)
    # Adjust retry logic if you want; here <4 triggers retry
    if score is None or (score < 3 and retry < RETRY_LIMIT):
        return "retry"
    return "end"

# === Retry state update ===
def refine(state: GraphState) -> GraphState:
    return {
        **state,
        "retry_count": state.get("retry_count", 0) + 1
    }

# === Build the LangGraph ===
builder = StateGraph(GraphState)
builder.add_node("grade", grading_tool)
builder.add_node("refine", refine)

builder.set_entry_point("grade")
builder.add_conditional_edges(
    "grade",
    reflect,
    {
        "retry": "refine",
        "end": END
    }
)
builder.add_edge("refine", "grade")

graph = builder.compile()
