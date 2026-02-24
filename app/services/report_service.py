from app.db import get_connection

class ReportService:

    def get_daily_report(self, day, month, year):
        conn = get_connection()
        cursor = conn.cursor()

        query = """
            SELECT p.Name,
                   SUM(ii.Quantity) AS TotalQty,
                   SUM(ii.Quantity * ii.UnitPrice) AS TotalSales
            FROM Invoices i
            JOIN InvoiceItems ii ON i.Id = ii.InvoiceId
            JOIN Products p ON p.Id = ii.ProductId
            WHERE DAY(i.CreatedAt) = ?
              AND MONTH(i.CreatedAt) = ?
              AND YEAR(i.CreatedAt) = ?
            GROUP BY p.Name
        """

        cursor.execute(query, day, month, year)
        rows = cursor.fetchall()
        conn.close()

        return [
            {
                "product": r[0],
                "qty": r[1],
                "total": float(r[2])
            }
            for r in rows
        ]
