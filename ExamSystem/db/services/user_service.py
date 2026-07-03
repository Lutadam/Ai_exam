from fastapi import HTTPException
from db.query_helpers import fetch_one
from db.services.password_utils import verify_password


def authenticate_user(username: str, password: str):
    user = fetch_one("""
        SELECT u.UserId, u.Username, u.UserRoleId, u.Password, r.userRole
        FROM user u
        JOIN userrole r ON u.UserRoleId = r.UserRoleId
        WHERE u.Username = %s
    """, (username,))

    if not user or not verify_password(password, user["Password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    del user["Password"]
    return user
