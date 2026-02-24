from app.db import get_connection

class InvoiceItemRepository:

    def insert(self, invoice_id, product_id, qty, price):
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO InvoiceItems (InvoiceId, ProductId, Quantity, UnitPrice)
            VALUES (?, ?, ?, ?)
        """, invoice_id, product_id, qty, price)
        conn.commit()
        conn.close()
