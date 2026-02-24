from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel, QTableWidget, QTableWidgetItem,
    QLineEdit, QMessageBox, QSpinBox, QComboBox, QFileDialog, QDateEdit
)
from PySide6.QtCore import Qt, QDate
from app.repository.employee_repository import EmployeeRepository
from app.repository.product_repository import ProductRepository
from app.repository.invoice_repository import InvoiceRepository
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import os

class MainView(QWidget):
    def __init__(self, user):
        super().__init__()
        self.user = user
        self.setWindowTitle("Coffee Takeaway - Main View")
        self.setMinimumSize(800, 600)

        self.employee_repo = EmployeeRepository()
        self.product_repo = ProductRepository()
        self.invoice_repo = InvoiceRepository()

        self.current_cart = []

        # Layout chính
        main_layout = QVBoxLayout()
        welcome_label = QLabel(f"Chào mừng, {self.user.username}!")
        main_layout.addWidget(welcome_label)

        # Nút điều hướng module
        nav_layout = QHBoxLayout()
        self.btn_employee = QPushButton("Quản lý nhân viên")
        self.btn_sell = QPushButton("Bán thức uống")
        self.btn_stats = QPushButton("Thống kê")
        self.btn_logout = QPushButton("Đăng xuất")

        nav_layout.addWidget(self.btn_employee)
        nav_layout.addWidget(self.btn_sell)
        nav_layout.addWidget(self.btn_stats)
        nav_layout.addWidget(self.btn_logout)
        main_layout.addLayout(nav_layout)

        # Nếu là staff → vô hiệu hóa thống kê
        if not self.user.is_admin():
            self.btn_stats.setEnabled(False)
            self.btn_stats.setToolTip("Chỉ Admin mới được truy cập")

        # Container module
        self.module_container = QVBoxLayout()
        main_layout.addLayout(self.module_container)

        self.setLayout(main_layout)

        # Connect sự kiện
        self.btn_employee.clicked.connect(self.show_employee_module)
        self.btn_sell.clicked.connect(self.show_sell_module)
        self.btn_stats.clicked.connect(self.show_stats_module)
        self.btn_logout.clicked.connect(self.logout)

        # Mặc định hiển thị module bán hàng
        self.show_sell_module()

    # --------------------------
    # Đăng xuất
    # --------------------------
    def logout(self):
        self.close()
        QMessageBox.information(self, "Logout", "Đăng xuất thành công!")

    # --------------------------
    # Module quản lý nhân viên
    # --------------------------
    def show_employee_module(self):
        self.clear_module()

        layout = QVBoxLayout()

        # Bảng hiển thị nhân viên
        self.employee_table = QTableWidget()
        self.employee_table.setColumnCount(5)
        self.employee_table.setHorizontalHeaderLabels(["ID", "Họ tên", "Phone", "Chức vụ", "Lương"])
        layout.addWidget(self.employee_table)

        # Form thêm/sửa
        form_layout = QHBoxLayout()
        self.input_name = QLineEdit(); self.input_name.setPlaceholderText("Họ tên")
        self.input_phone = QLineEdit(); self.input_phone.setPlaceholderText("Phone")
        self.input_position = QLineEdit(); self.input_position.setPlaceholderText("Chức vụ")
        self.input_salary = QLineEdit(); self.input_salary.setPlaceholderText("Lương")
        self.btn_add_emp = QPushButton("Thêm")
        self.btn_update_emp = QPushButton("Sửa")
        self.btn_delete_emp = QPushButton("Xóa")

        form_layout.addWidget(self.input_name)
        form_layout.addWidget(self.input_phone)
        form_layout.addWidget(self.input_position)
        form_layout.addWidget(self.input_salary)
        form_layout.addWidget(self.btn_add_emp)
        form_layout.addWidget(self.btn_update_emp)
        form_layout.addWidget(self.btn_delete_emp)

        layout.addLayout(form_layout)
        self.module_container.addLayout(layout)

        self.load_employees()

        self.btn_add_emp.clicked.connect(self.add_employee)
        self.btn_update_emp.clicked.connect(self.update_employee)
        self.btn_delete_emp.clicked.connect(self.delete_employee)

    def load_employees(self):
        self.employee_table.setRowCount(0)
        employees = self.employee_repo.get_all()
        for emp in employees:
            row = self.employee_table.rowCount()
            self.employee_table.insertRow(row)
            self.employee_table.setItem(row,0,QTableWidgetItem(str(emp.employee_id)))
            self.employee_table.setItem(row,1,QTableWidgetItem(emp.full_name))
            self.employee_table.setItem(row,2,QTableWidgetItem(emp.phone))
            self.employee_table.setItem(row,3,QTableWidgetItem(emp.position))
            self.employee_table.setItem(row,4,QTableWidgetItem(str(emp.salary)))

    def add_employee(self):
        name = self.input_name.text()
        phone = self.input_phone.text()
        pos = self.input_position.text()
        salary = self.input_salary.text()
        if not name or not salary:
            QMessageBox.warning(self, "Lỗi","Tên và Lương không được để trống")
            return
        self.employee_repo.add(name, phone, pos, float(salary))
        self.load_employees()

    def update_employee(self):
        row = self.employee_table.currentRow()
        if row <0:
            QMessageBox.warning(self,"Lỗi","Chọn nhân viên để sửa")
            return
        emp_id = int(self.employee_table.item(row,0).text())
        name = self.input_name.text()
        phone = self.input_phone.text()
        pos = self.input_position.text()
        salary = self.input_salary.text()
        self.employee_repo.update(emp_id,name,phone,pos,float(salary))
        self.load_employees()

    def delete_employee(self):
        row = self.employee_table.currentRow()
        if row<0:
            QMessageBox.warning(self,"Lỗi","Chọn nhân viên để xóa")
            return
        emp_id = int(self.employee_table.item(row,0).text())
        self.employee_repo.delete(emp_id)
        self.load_employees()

    # --------------------------
    # Module bán thức uống
    # --------------------------
    def show_sell_module(self):
        self.clear_module()
        layout = QVBoxLayout()

        form_layout = QHBoxLayout()
        self.cb_product = QComboBox()
        self.input_qty = QSpinBox(); self.input_qty.setMinimum(1); self.input_qty.setValue(1)
        self.btn_add_cart = QPushButton("Thêm vào giỏ")
        form_layout.addWidget(self.cb_product)
        form_layout.addWidget(self.input_qty)
        form_layout.addWidget(self.btn_add_cart)
        layout.addLayout(form_layout)

        self.cart_table = QTableWidget()
        self.cart_table.setColumnCount(5)
        self.cart_table.setHorizontalHeaderLabels(["Tên SP","Số lượng","Đơn giá","Thành tiền","Xóa"])
        layout.addWidget(self.cart_table)

        self.btn_export_pdf = QPushButton("Lưu hóa đơn (PDF)")
        layout.addWidget(self.btn_export_pdf)

        self.module_container.addLayout(layout)

        self.load_products()
        self.btn_add_cart.clicked.connect(self.add_to_cart)
        self.btn_export_pdf.clicked.connect(self.export_pdf)

    def load_products(self):
        self.cb_product.clear()
        self.products = self.product_repo.get_all()
        for p in self.products:
            self.cb_product.addItem(f"{p.product_name} - {p.unit_price} VND", p)

    def add_to_cart(self):
        product = self.cb_product.currentData()
        qty = self.input_qty.value()
        total = product.unit_price * qty
        self.current_cart.append({"product":product,"qty":qty,"total":total})
        self.refresh_cart()

    def refresh_cart(self):
        self.cart_table.setRowCount(0)
        for i, item in enumerate(self.current_cart):
            self.cart_table.insertRow(i)
            self.cart_table.setItem(i,0,QTableWidgetItem(item["product"].product_name))
            self.cart_table.setItem(i,1,QTableWidgetItem(str(item["qty"])))
            self.cart_table.setItem(i,2,QTableWidgetItem(str(item["product"].unit_price)))
            self.cart_table.setItem(i,3,QTableWidgetItem(str(item["total"])))
            btn_delete = QPushButton("Xóa")
            btn_delete.clicked.connect(lambda _, row=i: self.delete_cart_item(row))
            self.cart_table.setCellWidget(i,4,btn_delete)

    def delete_cart_item(self,row):
        if 0<=row<len(self.current_cart):
            self.current_cart.pop(row)
            self.refresh_cart()

    def export_pdf(self):
        if not self.current_cart:
            QMessageBox.warning(self,"Lỗi","Giỏ hàng trống")
            return
        path, _ = QFileDialog.getSaveFileName(self,"Lưu PDF","","PDF Files (*.pdf)")
        if not path:
            return
        c = canvas.Canvas(path,pagesize=(200*3, 300))
        y = 280
        total_amount = 0
        c.drawString(50,y,"HÓA ĐƠN BÁN HÀNG"); y-=20
        for item in self.current_cart:
            c.drawString(50,y,f"{item['product'].product_name} x {item['qty']} = {item['total']} VND")
            total_amount += item['total']
            y-=20
        c.drawString(50,y,f"Tổng: {total_amount} VND")
        c.save()
        QMessageBox.information(self,"PDF","Đã lưu hóa đơn PDF")
        # Lưu vào DB
        invoice_id = self.invoice_repo.create_invoice(total_amount, self.current_cart)
        self.current_cart.clear()
        self.refresh_cart()

    # --------------------------
    # Module thống kê
    # --------------------------
    def show_stats_module(self):
        self.clear_module()
        layout = QVBoxLayout()

        date_layout = QHBoxLayout()
        self.date_edit = QDateEdit()
        self.date_edit.setDate(QDate.currentDate())
        date_layout.addWidget(QLabel("Chọn ngày"))
        date_layout.addWidget(self.date_edit)
        self.btn_show_stats = QPushButton("Xuất thống kê")
        date_layout.addWidget(self.btn_show_stats)
        layout.addLayout(date_layout)

        self.stats_table = QTableWidget()
        self.stats_table.setColumnCount(3)
        self.stats_table.setHorizontalHeaderLabels(["Tên SP","Số lượng bán","Tổng tiền"])
        layout.addWidget(self.stats_table)
        self.module_container.addLayout(layout)

        self.btn_show_stats.clicked.connect(self.show_statistics)

    def show_statistics(self):
        date = self.date_edit.date().toPython()
        stats = self.invoice_repo.get_statistics_by_date(date)
        self.stats_table.setRowCount(0)
        for i, item in enumerate(stats):
            self.stats_table.insertRow(i)
            self.stats_table.setItem(i,0,QTableWidgetItem(item["product_name"]))
            self.stats_table.setItem(i,1,QTableWidgetItem(str(item["quantity"])))
            self.stats_table.setItem(i,2,QTableWidgetItem(str(item["total"])))

    # --------------------------
    # Hàm helper
    # --------------------------
    def clear_module(self):
        while self.module_container.count():
            child = self.module_container.takeAt(0)
            if child.widget():
                child.widget().deleteLater()
