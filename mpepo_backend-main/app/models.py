from sqlmodel import SQLModel, Field, Column, JSON
from typing import Optional, List, Dict, Any
from datetime import datetime


# ===========================
# PRODUCT MODEL
# ===========================
class Product(SQLModel, table=True):
    """
    Database model for products.
    - Stores stock levels for real-time inventory tracking.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    description: Optional[str] = None
    price: float
    tax_rate: float = 0.16
    stock: int = 0  # ✅ for inventory management
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ===========================
# SALE MODEL
# ===========================
class Sale(SQLModel, table=True):
    """
    Database model for sales transactions.
    - Stores items as JSON (list of SaleItem dicts).
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    sale_ref: str = Field(index=True, unique=True)
    items: List[Dict[str, Any]] = Field(sa_column=Column(JSON))  # ✅ JSON column
    subtotal: float
    tax: float
    total: float
    created_at: datetime = Field(default_factory=datetime.utcnow)


# ===========================
# INVOICE MODEL
# ===========================
class Invoice(SQLModel, table=True):
    """
    Database model for invoices.
    - Stores payload sent to tax authority as JSON.
    - Stores authority response as JSON.
    """
    id: Optional[int] = Field(default=None, primary_key=True)
    invoice_id: str = Field(index=True, unique=True)
    payload: Dict[str, Any] = Field(sa_column=Column(JSON))  # ✅ JSON payload
    submission_status: str
    authority_response: Optional[Dict[str, Any]] = Field(default=None, sa_column=Column(JSON))
    created_at: datetime = Field(default_factory=datetime.utcnow)
