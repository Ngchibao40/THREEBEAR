from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from app.controllers.report_controller import ReportController

class ReportView(QWidget):

    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()

        # Date input
        date_layout = QHBoxLayout()
        self.txt_day = QLineEdit(); self.txt_day.setPlaceholderText("Ngày")
        self.txt_month = QLineEdit(); self.txt_month.setPlaceholderText("Tháng")
        self.txt_year = QLineEdit(); self.txt_year.setPlaceholderText("Năm")

        self.btn_report = QPushButton("Xuất thống kê")

        date_layout.addWidget(self.txt_day)
        date_layout.addWidget(self.txt_month)
        date_layout.addWidget(self.txt_year)
        date_layout.addWidget(self.btn_report)

        layout.addLayout(date_layout)

        # Table
        self.table = QTableWidget()
        self.table.setColumnCount(3)
        self.table.setHorizontalHeaderLabels(["Sản phẩm", "Số lượng", "Tổng tiền"])
        layout.addWidget(self.table)

        self.setLayout(layout)

        self.controller = ReportController(self)
        self.btn_report.clicked.connect(self.on_run_report)

    def on_run_report(self):
        day = self.txt_day.text()
        month = self.txt_month.text()
        year = self.txt_year.text()

        self.controller.run_report(day, month, year)

    def render_report(self, data):
        self.table.setRowCount(len(data))
        for i, item in enumerate(data):
            self.table.setItem(i, 0, QTableWidgetItem(item["product"]))
            self.table.setItem(i, 1, QTableWidgetItem(str(item["qty"])))
            self.table.setItem(i, 2, QTableWidgetItem(str(item["total"])))

    def show_error(self, text):
        QMessageBox.warning(self, "Lỗi", text)
