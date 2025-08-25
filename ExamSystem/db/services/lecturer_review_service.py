from db.mysql_connect import get_connection

# -------------------------------
# Fetch all answers of a student for an exam
# -------------------------------
def get_student_exam_answers(exam_id: int, user_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT sa.StdAnswerId, sa.StdAnswer, sa.Feedback, sa.Score,
               sa.SecondFeedback, sa.SecondScore,
               sa.NeedReview, q.QuestionId, q.QuestionName AS QuestionText,
               q.QuestionMark AS TotalMark, sa.ExamId, sa.UserId
        FROM studentanswer sa
        JOIN question q ON sa.QuestionId = q.QuestionId
        WHERE sa.ExamId = %s AND sa.UserId = %s
        ORDER BY q.QuestionId
    """
    cursor.execute(query, (exam_id, user_id))
    results = cursor.fetchall()
    cursor.close()
    conn.close()
    return results

# -------------------------------
# Fetch basic student + exam info
# -------------------------------
def get_student_exam_info(exam_id: int, user_id: int):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    query = """
        SELECT u.Username AS StudentName, e.Title AS ExamTitle, m.ModuleName
        FROM studentexam se
        JOIN user u ON se.UserId = u.UserId
        JOIN exam e ON se.ExamId = e.ExamId
        JOIN module m ON e.ModuleId = m.ModuleId
        WHERE se.ExamId = %s AND se.UserId = %s
    """
    cursor.execute(query, (exam_id, user_id))
    result = cursor.fetchone()
    cursor.close()
    conn.close()
    return result

# -------------------------------
# Update first review
# -------------------------------
def update_student_answer(std_answer_id: int, score: int, feedback: str):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        UPDATE studentanswer
        SET Score = %s, Feedback = %s, NeedReview = 0
        WHERE StdAnswerId = %s
    """
    cursor.execute(query, (score, feedback, std_answer_id))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Updated successfully"}

# -------------------------------
# Update second review
# -------------------------------
def update_student_second_review(std_answer_id: int, second_score: int, second_feedback: str):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        UPDATE studentanswer
        SET SecondScore = %s, SecondFeedback = %s
        WHERE StdAnswerId = %s
    """
    cursor.execute(query, (second_score, second_feedback, std_answer_id))
    conn.commit()
    cursor.close()
    conn.close()
    return {"message": "Second review saved successfully"}

# -------------------------------
# Check if all questions are reviewed (first review)
# -------------------------------
def is_all_questions_reviewed(exam_id: int, user_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT COUNT(*) 
        FROM studentanswer
        WHERE ExamId = %s AND UserId = %s AND NeedReview = 1
    """
    cursor.execute(query, (exam_id, user_id))
    count = cursor.fetchone()[0]
    cursor.close()
    conn.close()
    return count == 0

# -------------------------------
# Update the StudentExam status
# -------------------------------
def update_student_exam_status(exam_id: int, user_id: int, status: str):
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        UPDATE studentexam
        SET Status = %s
        WHERE ExamId = %s AND UserId = %s
    """
    cursor.execute(query, (status, exam_id, user_id))
    conn.commit()
    cursor.close()
    conn.close()
