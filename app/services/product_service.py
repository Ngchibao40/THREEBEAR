from app.repository.product_repository import ProductRepository

class ProductService:

    def __init__(self):
        self.repo = ProductRepository()

    def get_all(self):
        return self.repo.get_all()
