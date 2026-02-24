import datetime
from app.repository.invoice_repository import InvoiceRepository
from app.repository.invoice_item_repository import InvoiceItemRepository

class InvoiceService:

    def __init__(self):
        self.inv_repo = InvoiceRepository()
        self.item_repo = InvoiceItemRepository()

    def create_invoice(self, items, user_id):
        total_amount = sum(i["qty"] * i["price"] for i in items)
        invoice_number = "INV" + datetime.datetime.now().strftime("%Y%m%d%H%M%S")

        invoice_id = self.inv_repo.insert(invoice_number, user_id, total_amount)

        for item in items:
            self.item_repo.insert(
                invoice_id,
                item["product_id"],
                item["qty"],
                item["price"]
            )

        return invoice_id, invoice_number, total_amount
