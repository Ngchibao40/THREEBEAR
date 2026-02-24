from app.services.auth_service import AuthService
from app.repository.user_repository import UserRepository

class LoginController:
    def __init__(self, view):
        self.view = view
        self.user_repo = UserRepository()        # ✅ tạo repository
        self.auth_service = AuthService(self.user_repo)  # ✅ truyền repo

    def handle_login(self, username, password):
        user = self.auth_service.login(username, password)

        if user:
            self.view.login_success(user)
        else:
            self.view.show_error("Sai tài khoản hoặc mật khẩu!")
