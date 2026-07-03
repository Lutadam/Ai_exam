from db.query_helpers import fetch_all, fetch_one, fetch_scalar, execute


def get_all_exams_with_student_progress(user_id: int):
    return fetch_all("""
        SELECT
            e.ExamId,
            e.Title,
            e.Description,
            e.Duration,
            e.Status AS ExamStatus,
            m.ModuleName,
            COALESCE(sa.Attempts, 0) AS Attempts,
            COALESCE(sa.Score, NULL) AS Score,
            (SELECT COUNT(*) FROM question q WHERE q.ExamId = e.ExamId) AS TotalQuestions,
            se.Status AS StudentExamStatus  -- This is the student's per-exam status
        FROM exam e
        JOIN module m ON e.ModuleId = m.ModuleId
        LEFT JOIN (
            SELECT ExamId, COUNT(*) AS Attempts, MAX(Score) AS Score
            FROM studentanswer
            WHERE UserId = %s AND IsFinalized = 1
            GROUP BY ExamId
        ) sa ON sa.ExamId = e.ExamId
        LEFT JOIN StudentExam se ON se.ExamId = e.ExamId AND se.UserId = %s
    """, (user_id, user_id))


def get_questions_for_exam(exam_id: int):
    print(f"Fetching questions for ExamId={exam_id}")
    questions = fetch_all("SELECT * FROM question WHERE ExamId = %s", (exam_id,))
    print(f"Fetched questions count: {len(questions)}")
    return questions


def submit_student_answer(user_id: int, exam_id: int, question_id: int, answer: str, is_finalized: bool, score: float, feedback: str):
    execute("""
        INSERT INTO studentanswer (UserId, ExamId, QuestionId, StdAnswer, IsFinalized, Score, feedback)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
    """, (user_id, exam_id, question_id, answer, is_finalized, score, feedback))


def update_student_answer(user_id: int, exam_id: int, question_id: int, answer: str, is_finalized: bool, score: float, feedback: str, second_score: float = None, second_feedback: str = None, needs_review: bool = False):
    execute("""
        UPDATE studentanswer
        SET StdAnswer = %s, IsFinalized = %s, Score = %s, feedback = %s, SecondScore = %s, SecondFeedback = %s, NeedReview = %s
        WHERE UserId = %s AND ExamId = %s AND QuestionId = %s
    """, (answer, is_finalized, score, feedback, second_score, second_feedback, needs_review, user_id, exam_id, question_id))


def get_exam_results(user_id: int, exam_id: int):
    return fetch_all("""
        SELECT q.QuestionName, sa.StdAnswer, sa.Score, sa.Feedback, sa.SecondScore, sa.SecondFeedback
        FROM studentanswer sa
        JOIN question q ON sa.QuestionId = q.QuestionId
        WHERE sa.UserId = %s AND sa.ExamId = %s AND sa.IsFinalized = 1
    """, (user_id, exam_id))


def is_exam_completed(user_id: int, exam_id: int) -> bool:
    count = fetch_scalar("""
        SELECT COUNT(*) FROM studentanswer
        WHERE UserId = %s AND ExamId = %s AND IsFinalized = 1
    """, (user_id, exam_id))
    return count > 0


def get_module_name_by_exam_id(exam_id: int) -> str:
    result = fetch_one("""
        SELECT m.ModuleName
        FROM Exam e
        JOIN Module m ON e.ModuleId = m.ModuleId
        WHERE e.ExamId = %s
    """, (exam_id,))
    if not result:
        raise ValueError("Module not found for given exam ID")
    return result["ModuleName"]


def get_question_with_model_answer(question_id: int) -> dict | None:
    return fetch_one("""
        SELECT QuestionName, ModelAnswer, QuestionMark
        FROM Question
        WHERE QuestionId = %s
    """, (question_id,))


def is_all_questions_graded(user_id: int, exam_id: int) -> bool:
    total_questions = fetch_scalar("SELECT COUNT(*) FROM question WHERE ExamId = %s", (exam_id,))
    finalized_count = fetch_scalar("""
        SELECT COUNT(*) FROM studentanswer
        WHERE UserId = %s AND ExamId = %s AND IsFinalized = 1
    """, (user_id, exam_id))
    return total_questions == finalized_count
