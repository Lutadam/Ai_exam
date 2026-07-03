import logging

from db.services import student_service, student_exam_service
from grader.model_router import route_model
from grader.model_evaluator.rag_pipeline import  evaluate_llm_output

# import threading

logger = logging.getLogger(__name__)


def process_grading(data: dict):
    question_data = student_service.get_question_with_model_answer(data["question_id"])
    if not question_data:
        raise ValueError(f"No question data found for question_id {data['question_id']}")

    student_answer = data["studentAnswer"]
    module_name = student_service.get_module_name_by_exam_id(data["exam_id"])
    if not module_name:
        raise ValueError(f"No module name found for exam_id {data['exam_id']}")

    graph = route_model(module_name)
    input_data = {
        "question": question_data["QuestionName"],
        "student_answer": student_answer,
        "model_answer": question_data["ModelAnswer"],
        "question_marks": question_data["QuestionMark"]
    }

    try:
        result = graph.invoke(input_data)
        if not result:
            raise ValueError(f"LLM grading returned no result for question_id {data['question_id']}")
    except Exception:
        logger.exception("Automated grading failed for question_id=%s, exam_id=%s", data["question_id"], data["exam_id"])
        student_service.update_student_answer(
            user_id=data["user_id"],
            exam_id=data["exam_id"],
            question_id=data["question_id"],
            answer=student_answer,
            is_finalized=data.get("is_finalized", True),
            score=0,
            feedback="Automated grading is temporarily unavailable. This answer has been flagged for manual review.",
            second_score=0,
            second_feedback="",
            needs_review=True,
        )
        student_exam_service.update_exam_status(data["user_id"], data["exam_id"], "pending")
        return

    print("LLM grading result:", result)

    first_raw_score = result.get("score", 0)
    total_score = (first_raw_score / 10) * question_data["QuestionMark"]

    gemma_result = evaluate_llm_output(
        module_name=module_name,
        question=question_data["QuestionName"],
        student_answer=student_answer,
        model_answer=question_data["ModelAnswer"],
        llm_result=result,
        question_marks=question_data["QuestionMark"]  # pass question marks 
    )
    print("Gemma validation result:", gemma_result)

    final_second_raw_score = gemma_result.get("score", 0) if gemma_result else 0
    total_second_score = (final_second_raw_score / 10) * question_data["QuestionMark"]
    second_feedback = gemma_result.get("feedback", "No feedback provided.") if gemma_result else "No feedback provided."
    needs_review = gemma_result.get("needs_review", False) if gemma_result else False

    student_service.update_student_answer(
        user_id=data["user_id"],
        exam_id=data["exam_id"],
        question_id=data["question_id"],
        answer=student_answer,
        is_finalized=data.get("is_finalized", True),
        score=total_score,
        feedback=result.get("feedback", "No feedback provided."),
        second_score=total_second_score,
        second_feedback=second_feedback,
        needs_review=needs_review,
    )

    if student_service.is_all_questions_graded(data["user_id"], data["exam_id"]):
        student_exam_service.update_exam_status(data["user_id"], data["exam_id"], "reviewing")
    else:
        student_exam_service.update_exam_status(data["user_id"], data["exam_id"], "pending")

