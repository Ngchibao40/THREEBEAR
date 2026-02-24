from dataclasses import dataclass

@dataclass
class InvoiceItem:
    id: int
    invoice_id: int
    product_id: int
    quantity: int
    unit_price: float
    line_total: float
