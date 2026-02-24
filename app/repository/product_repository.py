from app.db import get_connection
from app.models.product_model import Product

class ProductRepository:
    def get_all(self):
        conn = get_connection()
        cursor = conn.cursor()

        # Sửa tên cột theo database thật
        cursor.execute("SELECT ProductID, ProductName, UnitPrice FROM Products")
        rows = cursor.fetchall()
        conn.close()

        products = []
        for row in rows:
            products.append(Product(
                product_id=row.ProductID,
                product_name=row.ProductName,
                unit_price=row.UnitPrice
            ))
        return products
