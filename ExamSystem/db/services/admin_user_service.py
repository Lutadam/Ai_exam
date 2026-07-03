from db.query_helpers import fetch_all, execute
from db.services.password_utils import hash_password


def get_all_users():
    return fetch_all("""
        SELECT u.UserId, u.Username, u.UserRoleId, r.UserRole
        FROM user u
        JOIN userrole r ON u.UserRoleId = r.UserRoleId
    """)


def create_user(username: str, password: str, role_id: int):
    execute(
        "INSERT INTO user (Username, Password, UserRoleId) VALUES (%s, %s, %s)",
        (username, hash_password(password), role_id),
    )


def update_user(user_id: int, username: str, password: str, role_id: int):
    execute("""
        UPDATE user
        SET Username = %s, Password = %s, UserRoleId = %s
        WHERE UserId = %s
    """, (username, hash_password(password), role_id, user_id))


def delete_user(user_id: int):
    execute("DELETE FROM user WHERE UserId = %s", (user_id,))
