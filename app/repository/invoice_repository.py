from app.db import get_connection

class InvoiceRepository:

    def insert(self, invoice_number, user_id, total_amount):
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO Invoices (InvoiceNumber, CreatedByUserId, TotalAmount)
            VALUES (?, ?, ?)
        """, invoice_number, user_id, total_amount)

        conn.commit()
        new_id = cursor.execute("SELECT SCOPE_IDENTITY()").fetchone()[0]
        conn.close()
        return new_id
