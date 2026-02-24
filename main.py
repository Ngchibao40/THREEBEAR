import sys
import os
from PySide6.QtWidgets import QApplication
from app.views.login_view import LoginView

def ensure_directories():
    """
    Tạo thư mục lưu hóa đơn PDF nếu chưa tồn tại.
    """
    if not os.path.exists("invoices_pdf"):
        os.makedirs("invoices_pdf")

def main():
    ensure_directories()

    app = QApplication(sys.argv)

    login = LoginView()
    login.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()
