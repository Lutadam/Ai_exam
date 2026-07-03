from typing import List, Dict, Any

from db.query_helpers import fetch_all, fetch_one, fetch_scalar, execute, get_cursor


def get_all_exams():
    return fetch_all("""
        SELECT e.ExamId, e.Title, e.Description, e.Duration, e.Status, e.CreatedAt, m.ModuleName, COUNT(q.QuestionId) AS QuestionCount
        FROM exam e
        JOIN module m ON e.ModuleId = m.ModuleId
        LEFT JOIN question q ON e.ExamId = q.ExamId
        GROUP BY e.ExamId
    """)


def get_total_students():
    return fetch_scalar("SELECT COUNT(*) FROM user WHERE UserRoleId = 3")


def add_question(exam_id: int, data: Dict[str, Any]):
    execute("""
        INSERT INTO question (QuestionName, QuestionMark, ModelAnswer, ModuleId, ExamId)
        VALUES (%s, %s, %s, %s, %s)
    """, (
        data.get("question"),
        data.get("points"),
        data.get("modelAnswer", ""),
        data.get("moduleId"),
        exam_id
    ))
    return {"message": "Question added successfully"}


def delete_exam(exam_id: int):
    with get_cursor(commit=True) as cursor:
        cursor.execute("DELETE FROM studentexam WHERE ExamId = %s", (exam_id,))
        cursor.execute("DELETE FROM question WHERE ExamId = %s", (exam_id,))
        cursor.execute("DELETE FROM exam WHERE ExamId = %s", (exam_id,))
    return {"message": "Exam deleted"}


def get_questions_with_module_by_exam_id(exam_id: int):
    return fetch_all("""
        SELECT q.QuestionId, q.QuestionName, q.QuestionMark, q.ModelAnswer, m.ModuleName
        FROM question q
        JOIN module m ON q.ModuleId = m.ModuleId
        WHERE q.ExamId = %s
    """, (exam_id,))


def create_exam(exam_data: Dict[str, Any]):
    with get_cursor(commit=True) as cursor:
        cursor.execute(
            """
            INSERT INTO exam (ModuleId, Title, Description, Duration, Status)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                exam_data["moduleId"],
                exam_data["title"],
                exam_data["description"],
                exam_data["duration"],
                exam_data["status"],
            )
        )
        exam_id = cursor.lastrowid

        cursor.execute("SELECT UserId from user WHERE UserRoleId=3")
        students = cursor.fetchall()

        for (student_id,) in students:
            cursor.execute(
                """
                INSERT INTO studentexam (UserId, ExamId, Status, SubmittedAt)
                VALUES (%s, %s, %s, %s)
                """,
                (student_id, exam_id, exam_data["status"], None,)
            )
    return exam_id


def add_questions_to_exam(exam_id: int, questions: List[Dict[str, Any]]):
    with get_cursor(commit=True) as cursor:
        for q in questions:
            cursor.execute("""
                INSERT INTO question (QuestionName, QuestionMark, ModelAnswer, ExamId, ModuleId)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                q.get("questionName"),
                q.get("questionMark"),
                q.get("modelAnswer", ""),
                exam_id,
                q.get("moduleId")  # IMPORTANT: moduleId must be present in question payload or fixed logic needed
            ))


def get_modules():
    return fetch_all("SELECT ModuleId, ModuleName FROM module")


def get_exam_by_id(exam_id: int):
    with get_cursor(dictionary=True) as cursor:
        cursor.execute("SELECT * FROM exam WHERE ExamId = %s", (exam_id,))
        exam = cursor.fetchone()

        cursor.execute("""
            SELECT QuestionId, QuestionName, QuestionMark, ModelAnswer
            FROM question
            WHERE ExamId = %s
        """, (exam_id,))
        questions = cursor.fetchall()

    return {"exam": exam, "questions": questions}


def update_exam(exam_id: int, title: str, description: str, duration: int, status: str):
    with get_cursor(commit=True) as cursor:
        cursor.execute("""
            UPDATE exam
            SET Title = %s,
                Description = %s,
                Duration = %s,
                Status = %s
            WHERE ExamId = %s
        """, (title, description, duration, status, exam_id))

        cursor.execute("""
            UPDATE studentexam
            SET Status = %s
            WHERE ExamId = %s
        """, (status, exam_id))


def update_exam_questions(exam_id: int, questions: List[Dict[str, Any]]):
    with get_cursor(commit=True) as cursor:
        # Delete old questions first
        cursor.execute("DELETE FROM question WHERE ExamId = %s", (exam_id,))

        # Insert new questions
        for q in questions:
            cursor.execute("""
                INSERT INTO question (QuestionName, QuestionMark, ModelAnswer, ModuleId, ExamId)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                q.get("questionName"),
                q.get("questionMark"),
                q.get("modelAnswer", ""),
                q.get("moduleId"),
                exam_id
            ))


def delete_question(question_id: int):
    execute("DELETE FROM question WHERE QuestionId = %s", (question_id,))


def get_exam_results(exam_id):
    return fetch_all("""
        SELECT
            u.Username AS studentName,
            u.UserId,
            se.Status,
            se.SubmittedAt,
            COALESCE(SUM(sa.SecondScore), 0) AS totalScore,
            ROUND(
                COALESCE(SUM(sa.SecondScore), 0) / NULLIF(SUM(q.QuestionMark), 0) * 100,
                2
            ) AS percentage
        FROM studentexam se
        JOIN `user` u ON se.UserId = u.UserId
        LEFT JOIN studentanswer sa ON se.ExamId = sa.ExamId AND se.UserId = sa.UserId
        LEFT JOIN question q ON q.ExamId = se.ExamId
        WHERE se.ExamId = %s
        GROUP BY se.UserId, se.SubmittedAt, u.Username, u.UserId, se.Status
    """, (exam_id,))
