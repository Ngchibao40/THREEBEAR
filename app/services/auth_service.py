import bcrypt
from app.repository.user_repository import UserRepository

class AuthService:
    def __init__(self, repo):
        self.repo = repo

    def login(self, username, password):
        user = self.repo.get_by_username(username)

        if not user:
            return None

        # So sánh mật khẩu trực tiếp
        if password == user.password:
            return user

        return None

