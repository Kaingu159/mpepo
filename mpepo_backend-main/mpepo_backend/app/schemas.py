from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime


# ===========================
# PRODUCT SCHEMAS
# ===========================
class ProductCreate(BaseModel):
    """
    Schema for creating a new product.
    - Used when adding new products to the DB.
    """
    name: str
    price: float
    tax_rate: Optional[float] = 0.16
    stock: Optional[int] = 0
    description: Optional[str] = None


class ProductRead(ProductCreate):
    """
    Schema for reading product details from DB.
    - Extends ProductCreate but adds `id` and `created_at`.
    """
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # allows ORM objects to be converted directly


# -------- SALE ITEM SCHEMAS --------
class SaleItemCreate(BaseModel):
    """Item being sold (input schema)."""
    product_id: int
    quantity: int
    price: float
    tax_rate: float


class SaleItem(BaseModel):
    """Item in a completed sale (output schema)."""
    product_id: int
    name: str
    quantity: int
    price: float
    tax_rate: float
    line_subtotal: float
    line_tax: float
    line_total: float


# -------- SALES SCHEMAS --------
class SaleCreate(BaseModel):
    """Schema for creating a sale (request payload)."""
    sale_ref: str
    items: List[SaleItemCreate]
    # Totals will be calculated in crud.py, not by client
    subtotal: Optional[float] = 0
    tax: Optional[float] = 0
    total: Optional[float] = 0


class SaleRead(BaseModel):
    """Schema for reading a sale (response payload)."""
    id: int
    sale_ref: str
    items: List[SaleItem]
    subtotal: float
    tax: float
    total: float
    created_at: datetime

    class Config:
        from_attributes = True


# ===========================
# INVOICE SCHEMAS
# ===========================
class Item(BaseModel):
    """
    Schema for invoice line items.
    - Similar to SaleItem but more generic (for tax authority payload).
    """
    product_id: int
    name: str
    qty: int
    unit_price: float
    tax_rate: float
    line_total: float


class InvoicePayload(BaseModel):
    """
    Payload schema sent to tax authority.
    """
    invoice_id: str
    date: str
    seller: dict
    buyer: dict
    items: List[Item]
    total_amount: float
    tax_amount: float
    currency: Optional[str] = "ZMW"


class InvoiceRead(BaseModel):
    """
    Schema for reading invoice records from DB.
    - Includes authority response and created timestamp.
    """
    id: int
    invoice_id: str
    payload: Dict[str, Any]
    submission_status: str
    authority_response: Optional[Dict[str, Any]]
    created_at: datetime

    class Config:
        from_attributes = True


# ===========================
# CART AND RECEIPT SCHEMAS
# ===========================
class CartItem(BaseModel):
    """
    Schema for an item in the shopping cart.
    """
    product_id: int
    name: str
    price: float
    quantity: int
    tax_rate: float


class Cart(BaseModel):
    """
    Schema for the shopping cart.
    - Includes totals and optional discount.
    """
    items: List[CartItem]
    subtotal: float
    total_tax: float
    total: float
    discount: Optional[float] = 0.0


class Receipt(BaseModel):
    """
    Schema for a completed sale receipt.
    - Similar to SaleRead but simplified for customer receipt.
    """
    sale_ref: str
    date: datetime
    items: List[SaleItem]   # ✅ Now correctly references SaleItem
    subtotal: float
    tax: float
    total: float
    payment_method: Optional[str] = "cash"


# ===========================
# REPORT SCHEMAS
# ===========================
class DailySalesReport(BaseModel):
    """
    Schema for daily sales summary reports.
    """
    date: str
    total_sales: int
    total_revenue: float
    total_tax: float
    total_subtotal: float
    sales: List[Dict[str, Any]]


class TaxSummaryReport(BaseModel):
    """
    Schema for tax summary reports.
    - Aggregates tax collection and sales info.
    """
    total_tax_collected: float
    total_sales_amount: float
    total_before_tax: float
    tax_breakdown: Dict[str, Any]
    total_transactions: int


class ProductSalesReport(BaseModel):
    """
    Schema for product-level sales analysis.
    """
    product_analysis: Dict[str, Any]
    total_products_analyzed: int
