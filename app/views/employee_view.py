from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QTableWidget,
    QTableWidgetItem
)
from app.controllers.employee_controller import EmployeeController

class EmployeeView(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # Input fields
        input_layout = QHBoxLayout()

        self.txt_full = QLineEdit(); self.txt_full.setPlaceholderText("Họ tên")
        self.txt_email = QLineEdit(); self.txt_email.setPlaceholderText("Email")
        self.txt_phone = QLineEdit(); self.txt_phone.setPlaceholderText("SĐT")
        self.txt_addr = QLineEdit(); self.txt_addr.setPlaceholderText("Địa chỉ")

        input_layout.addWidget(self.txt_full)
        input_layout.addWidget(self.txt_email)
        input_layout.addWidget(self.txt_phone)
        input_layout.addWidget(self.txt_addr)

        layout.addLayout(input_layout)

        # Buttons
        btn_layout = QHBoxLayout()
        self.btn_add = QPushButton("Thêm")
        self.btn_update = QPushButton("Sửa")
        self.btn_delete = QPushButton("Xóa")

        btn_layout.addWidget(self.btn_add)
        btn_layout.addWidget(self.btn_update)
        btn_layout.addWidget(self.btn_delete)

        layout.addLayout(btn_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["ID", "Họ tên", "Email", "SĐT", "Địa chỉ"])
        layout.addWidget(self.table)

        self.setLayout(layout)

        # Controller
        self.controller = EmployeeController(self)
        self.controller.load_employees()

        # Connect signals
        self.btn_add.clicked.connect(self.on_add)
        self.btn_update.clicked.connect(self.on_update)
        self.btn_delete.clicked.connect(self.on_delete)

    def render_employee_table(self, data):
        self.table.setRowCount(len(data))

        for row_idx, emp in enumerate(data):
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(emp.id)))
            self.table.setItem(row_idx, 1, QTableWidgetItem(emp.full_name))
            self.table.setItem(row_idx, 2, QTableWidgetItem(emp.email))
            self.table.setItem(row_idx, 3, QTableWidgetItem(emp.phone))
            self.table.setItem(row_idx, 4, QTableWidgetItem(emp.address))

    def get_selected_id(self):
        row = self.table.currentRow()
        if row < 0:
            return None
        return int(self.table.item(row, 0).text())

    def on_add(self):
        self.controller.add_employee(
            self.txt_full.text(), self.txt_email.text(),
            self.txt_phone.text(), self.txt_addr.text(), None
        )

    def on_update(self):
        emp_id = self.get_selected_id()
        if emp_id:
            self.controller.update_employee(
                emp_id,
                self.txt_full.text(),
                self.txt_email.text(),
                self.txt_phone.text(),
                self.txt_addr.text()
            )

    def on_delete(self):
        emp_id = self.get_selected_id()
        if emp_id:
            self.controller.delete_employee(emp_id)
