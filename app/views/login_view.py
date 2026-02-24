from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton, QMessageBox
)
from app.controllers.login_controller import LoginController
from app.views.main_view import MainView

class LoginView(QWidget):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Đăng nhập hệ thống")

        layout = QVBoxLayout()

        self.lbl_title = QLabel("COFFEE TAKEAWAY - LOGIN")
        layout.addWidget(self.lbl_title)

        self.txt_user = QLineEdit()
        self.txt_user.setPlaceholderText("Tên đăng nhập")
        layout.addWidget(self.txt_user)

        self.txt_pass = QLineEdit()
        self.txt_pass.setPlaceholderText("Mật khẩu")
        self.txt_pass.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.txt_pass)

        self.btn_login = QPushButton("Đăng nhập")
        layout.addWidget(self.btn_login)

        self.setLayout(layout)

        self.controller = LoginController(self)
        self.btn_login.clicked.connect(self.on_login_click)

    def on_login_click(self):
        username = self.txt_user.text().strip()
        password = self.txt_pass.text().strip()
        self.controller.handle_login(username, password)

    def login_success(self, user):
        msg = QMessageBox()
        msg.setText("Đăng nhập thành công!")
        msg.exec()

        self.hide()
        self.main_view = MainView(user)
        self.main_view.show()

    def show_error(self, text):
        QMessageBox.warning(self, "Lỗi đăng nhập", text)
