from fastapi import APIRouter, HTTPException
from typing import List
from pydantic import BaseModel
import db.services.lecturer_review_service as review_service

router = APIRouter(
    prefix="/lecturer/exams",
    tags=["Lecturer Review"]
)

# -------------------------------
# Pydantic models
# -------------------------------
class QuestionReview(BaseModel):
    StdAnswerId: int
    Score: int
    Feedback: str

class SecondQuestionReview(BaseModel):
    StdAnswerId: int
    SecondScore: int
    SecondFeedback: str

class StudentExamReview(BaseModel):
    Questions: List[QuestionReview]

# -------------------------------
# GET student exam + answers
# -------------------------------
@router.get("/{exam_id}/review/{user_id}")
def get_student_exam(exam_id: int, user_id: int):
    exam_info = review_service.get_student_exam_info(exam_id, user_id)
    if not exam_info:
        raise HTTPException(status_code=404, detail="Exam or student not found")
    questions = review_service.get_student_exam_answers(exam_id, user_id)
    return {
        "ExamId": exam_id,
        "StudentName": exam_info["StudentName"],
        "Title": exam_info["ExamTitle"],
        "ModuleName": exam_info["ModuleName"],
        "Questions": questions
    }

# -------------------------------
# PUT first review for a question
# -------------------------------
@router.put("/{exam_id}/review/{user_id}/question/{std_answer_id}")
def review_question(exam_id: int, user_id: int, std_answer_id: int, review: QuestionReview):
    try:
        review_service.update_student_answer(
            std_answer_id=std_answer_id,
            score=review.Score,
            feedback=review.Feedback
        )
        # If all questions reviewed, update studentexam status
        if review_service.is_all_questions_reviewed(exam_id, user_id):
            review_service.update_student_exam_status(exam_id, user_id, "completed")
        return {"message": "Question review saved successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

# -------------------------------
# PUT second review for a question
# -------------------------------
@router.put("/{exam_id}/review/{user_id}/question/{std_answer_id}/second")
def review_second_question(exam_id: int, user_id: int, std_answer_id: int, review: SecondQuestionReview):
    try:
        review_service.update_student_second_review(
            std_answer_id=std_answer_id,
            second_score=review.SecondScore,
            second_feedback=review.SecondFeedback
        )
        return {"message": "Second review saved successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
# -------------------------------
# PUT finalize review and complete exam
# -------------------------------
@router.put("/{exam_id}/review/{user_id}/finalize")
def finalize_review(exam_id: int, user_id: int):
    try:
        # Mark all questions as reviewed (NeedReview = 0)
        questions = review_service.get_student_exam_answers(exam_id, user_id)
        for q in questions:
            if q["NeedReview"] == 1:
                review_service.update_student_answer(
                    std_answer_id=q["StdAnswerId"],
                    score=q.get("Score", 0),
                    feedback=q.get("Feedback", "")
                )
        # Update student exam status to completed
        review_service.update_student_exam_status(exam_id, user_id, "completed")
        return {"message": "Exam review finalized and marked as complete"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
