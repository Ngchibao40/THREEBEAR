from app.services.invoice_service import InvoiceService

class InvoiceController:

    def __init__(self, view, user):
        self.view = view
        self.service = InvoiceService()
        self.user = user

    def save_invoice(self, items):
        invoice_id, invoice_number, total_amount = self.service.create_invoice(items, self.user.id)

        self.view.export_pdf(invoice_number, items, total_amount)
        self.view.show_message("Lưu hóa đơn + Xuất PDF thành công!")
        self.view.clear_cart()
