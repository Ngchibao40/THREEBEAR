from app.db import get_connection
from app.models.user_model import User


class UserRepository:
    def get_by_username(self, username):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT UserID, Username, Password, Role
            FROM Users
            WHERE Username = ?
        """,
            username,
        )

        row = cursor.fetchone()
        conn.close()

        if row:
            return User(
                user_id=row.UserID,
                username=row.Username,
                password=row.Password,  # LƯU Ý: Password, không phải PasswordHash
                role=row.Role,
            )
        else:
            return None
