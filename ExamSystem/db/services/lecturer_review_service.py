from db.query_helpers import fetch_all, fetch_one, fetch_scalar, execute


# -------------------------------
# Fetch all answers of a student for an exam
# -------------------------------
def get_student_exam_answers(exam_id: int, user_id: int):
    return fetch_all("""
        SELECT sa.StdAnswerId, sa.StdAnswer, sa.Feedback, sa.Score,
               sa.SecondFeedback, sa.SecondScore,
               sa.NeedReview, q.QuestionId, q.QuestionName AS QuestionText,
               q.QuestionMark AS TotalMark, sa.ExamId, sa.UserId
        FROM studentanswer sa
        JOIN question q ON sa.QuestionId = q.QuestionId
        WHERE sa.ExamId = %s AND sa.UserId = %s
        ORDER BY q.QuestionId
    """, (exam_id, user_id))


# -------------------------------
# Fetch basic student + exam info
# -------------------------------
def get_student_exam_info(exam_id: int, user_id: int):
    return fetch_one("""
        SELECT u.Username AS StudentName, e.Title AS ExamTitle, m.ModuleName
        FROM studentexam se
        JOIN user u ON se.UserId = u.UserId
        JOIN exam e ON se.ExamId = e.ExamId
        JOIN module m ON e.ModuleId = m.ModuleId
        WHERE se.ExamId = %s AND se.UserId = %s
    """, (exam_id, user_id))


# -------------------------------
# Update first review
# -------------------------------
def update_student_answer(std_answer_id: int, score: int, feedback: str):
    execute("""
        UPDATE studentanswer
        SET Score = %s, Feedback = %s, NeedReview = 0
        WHERE StdAnswerId = %s
    """, (score, feedback, std_answer_id))
    return {"message": "Updated successfully"}


# -------------------------------
# Update second review
# -------------------------------
def update_student_second_review(std_answer_id: int, second_score: int, second_feedback: str):
    execute("""
        UPDATE studentanswer
        SET SecondScore = %s, SecondFeedback = %s
        WHERE StdAnswerId = %s
    """, (second_score, second_feedback, std_answer_id))
    return {"message": "Second review saved successfully"}


# -------------------------------
# Check if all questions are reviewed (first review)
# -------------------------------
def is_all_questions_reviewed(exam_id: int, user_id: int):
    count = fetch_scalar("""
        SELECT COUNT(*)
        FROM studentanswer
        WHERE ExamId = %s AND UserId = %s AND NeedReview = 1
    """, (exam_id, user_id))
    return count == 0


# -------------------------------
# Update the StudentExam status
# -------------------------------
def update_student_exam_status(exam_id: int, user_id: int, status: str):
    execute("""
        UPDATE studentexam
        SET Status = %s
        WHERE ExamId = %s AND UserId = %s
    """, (status, exam_id, user_id))
