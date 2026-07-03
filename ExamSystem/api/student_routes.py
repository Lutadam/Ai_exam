from fastapi import APIRouter, HTTPException, BackgroundTasks, Depends
from typing import List, Dict
from db.services import student_service, student_exam_service
from backtask.bgtask import process_grading
from pydantic import BaseModel
from auth.dependencies import require_role

router = APIRouter(prefix="/student", tags=["Student"], dependencies=[Depends(require_role("Student"))])

# 1. Get all exams with progress info (no filtering — frontend handles it)
@router.get("/exams/all")
def get_all_exams(user_id: int):
    return student_service.get_all_exams_with_student_progress(user_id)

# 2. Get all questions for an exam
@router.get("/exams/{exam_id}/questions", response_model=List[Dict])
def get_exam_questions(exam_id: int):
    print(f"Received request for exam questions with ExamId={exam_id}")
    questions = student_service.get_questions_for_exam(exam_id)
    if not questions:
        raise HTTPException(status_code=404, detail="No questions found for this exam")
    return questions

# 3. Submit an answer for a question
class SubmitAnswerRequest(BaseModel):
    user_id: int
    exam_id: int
    question_id: int
    studentAnswer: str
    is_finalized: bool = False

@router.post("/submit")
def submit_answer(data: dict, background_tasks: BackgroundTasks):
    print("Received data:", data)

    # Save initial answer (draft or final)
    student_service.submit_student_answer(
        user_id=data["user_id"],
        exam_id=data["exam_id"],
        question_id=data["question_id"],
        answer=data["studentAnswer"],
        is_finalized=data.get("is_finalized", False),
        score=0,
        feedback=None
    )

    student_exam_service.update_exam_status(data["user_id"], data["exam_id"], "pending")

    # Run grading only in background if finalized
    if data.get("is_finalized"):
        background_tasks.add_task(process_grading, data)
        print("[Main Thread] Submitted grading task to executor")

    return {"message": "Answer submitted"}  # ✅ Immediate response

# 4. Get results for a completed exam
@router.get("/results/{exam_id}")
def get_results_for_exam(exam_id: int, user_id: int):
    return student_service.get_exam_results(user_id, exam_id)

# 5. Check if a student has completed an exam
@router.get("/exams/{exam_id}/completed")
def check_exam_completion(exam_id: int, user_id: int):
    completed = student_service.is_exam_completed(user_id, exam_id)
    return {"completed": completed}

@router.get("/exam/{exam_id}/module")
def get_module_name_by_exam_id(exam_id: int):
    module_name = student_service.get_module_name_by_exam_id(exam_id)
    return {"module_name": module_name}


