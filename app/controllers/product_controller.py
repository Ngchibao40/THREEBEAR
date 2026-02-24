from app.services.product_service import ProductService

class ProductController:

    def __init__(self, view):
        self.view = view
        self.service = ProductService()

    def load_products(self):
        products = self.service.get_all()
        self.view.render_products(products)
