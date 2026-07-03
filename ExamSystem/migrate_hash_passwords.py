"""
One-time migration: hash any plaintext passwords still stored in the `user` table.

Run once after deploying the bcrypt changes:
    python migrate_hash_passwords.py

Safe to re-run: rows already holding a bcrypt hash (prefix $2b$/$2a$/$2y$) are skipped.
"""
from db.mysql_connect import get_connection
from db.services.password_utils import hash_password

BCRYPT_PREFIXES = ("$2a$", "$2b$", "$2y$")

def migrate():
    conn = get_connection()
    if not conn:
        print("[ERROR] Could not connect to database")
        return

    cursor = conn.cursor(dictionary=True)
    update_cursor = conn.cursor()
    try:
        cursor.execute("SELECT UserId, Password FROM user")
        users = cursor.fetchall()

        migrated = 0
        for user in users:
            password = user["Password"] or ""
            if password.startswith(BCRYPT_PREFIXES):
                continue
            update_cursor.execute(
                "UPDATE user SET Password = %s WHERE UserId = %s",
                (hash_password(password), user["UserId"]),
            )
            migrated += 1

        conn.commit()
        print(f"[DONE] Hashed {migrated} of {len(users)} user password(s).")
    finally:
        cursor.close()
        update_cursor.close()
        conn.close()

if __name__ == "__main__":
    migrate()
