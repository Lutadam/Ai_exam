from fastapi import APIRouter, Depends
from db.services import student_result_service
from auth.dependencies import require_role

router = APIRouter(dependencies=[Depends(require_role("Student"))])

@router.get("/student/results/{user_id}/{exam_id}")
def get_student_exams(user_id: int, exam_id: int):
    return student_result_service.get_student_results(user_id, exam_id)