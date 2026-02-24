# main.py
from PySide6.QtWidgets import QApplication
from View.login_view import LoginView
import sys

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = LoginView()      # ✅ Tạo cửa sổ LoginView
    window.show()             # ✅ Bắt buộc phải gọi show()
    sys.exit(app.exec())

