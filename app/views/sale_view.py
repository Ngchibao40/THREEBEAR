from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QComboBox,
    QSpinBox, QTableWidget, QTableWidgetItem, QMessageBox
)
from app.controllers.product_controller import ProductController
from app.controllers.invoice_controller import InvoiceController

class SaleView(QWidget):

    def __init__(self, user):
        super().__init__()

        self.user = user
        self.cart = []

        layout = QVBoxLayout()

        # Select product
        product_layout = QHBoxLayout()

        self.cbo_product = QComboBox()
        self.spin_qty = QSpinBox(); self.spin_qty.setRange(1, 50)

        self.btn_add = QPushButton("Thêm vào giỏ")

        product_layout.addWidget(QLabel("Sản phẩm:"))
        product_layout.addWidget(self.cbo_product)
        product_layout.addWidget(QLabel("Số lượng:"))
        product_layout.addWidget(self.spin_qty)
        product_layout.addWidget(self.btn_add)

        layout.addLayout(product_layout)

        # Cart table
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["Tên", "SL", "Đơn giá", "Thành tiền"])
        layout.addWidget(self.table)

        self.btn_save = QPushButton("Lưu hóa đơn + Xuất PDF")
        layout.addWidget(self.btn_save)

        self.setLayout(layout)

        # Controller
        self.prod_controller = ProductController(self)
        self.inv_controller = InvoiceController(self, user)
        self.prod_controller.load_products()

        self.btn_add.clicked.connect(self.add_to_cart)
        self.btn_save.clicked.connect(self.save_invoice)

    def render_products(self, data):
        self.product_data = data
        self.cbo_product.clear()
        for p in data:
            self.cbo_product.addItem(f"{p.name} - {p.price}đ", p)

    def add_to_cart(self):
        product = self.cbo_product.currentData()
        qty = self.spin_qty.value()

        line_total = qty * product.price

        self.cart.append({
            "product_id": product.id,
            "name": product.name,
            "qty": qty,
            "price": product.price,
            "line_total": line_total
        })

        self.refresh_cart()

    def refresh_cart(self):
        self.table.setRowCount(len(self.cart))
        for i, item in enumerate(self.cart):
            self.table.setItem(i, 0, QTableWidgetItem(item["name"]))
            self.table.setItem(i, 1, QTableWidgetItem(str(item["qty"])))
            self.table.setItem(i, 2, QTableWidgetItem(str(item["price"])))
            self.table.setItem(i, 3, QTableWidgetItem(str(item["line_total"])))

    def save_invoice(self):
        if not self.cart:
            QMessageBox.warning(self, "Lỗi", "Giỏ hàng đang trống!")
            return

        self.inv_controller.save_invoice(self.cart)

    # Called by the controller
    def export_pdf(self, invoice_number, items, total):
        from reportlab.platypus import SimpleDocTemplate, Paragraph
        from reportlab.lib.styles import getSampleStyleSheet

        doc = SimpleDocTemplate(f"invoices_pdf/{invoice_number}.pdf")
        styles = getSampleStyleSheet()

        story = [
            Paragraph(f"HÓA ĐƠN: {invoice_number}", styles["Heading1"])
        ]

        for i in items:
            story.append(Paragraph(
                f"{i['name']} - SL: {i['qty']} - Giá: {i['price']} - Thành tiền: {i['line_total']}",
                styles["Normal"]
            ))

        story.append(Paragraph(f"Tổng tiền: {total}", styles["Heading2"]))

        doc.build(story)

    def show_message(self, text):
        QMessageBox.information(self, "Thông báo", text)

    def clear_cart(self):
        self.cart = []
        self.refresh_cart()
