from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, SQLModel
from .database import engine, get_session, init_db  # 🔹 Local DB utilities
from . import crud, schemas, models, tax_client

# ------------------------------------------------------------
# Mpepo Kitchen POS API (Main Entry Point)
# ------------------------------------------------------------
# This file defines the FastAPI app, initializes the database,
# and exposes endpoints for Products, Sales, Invoices, and Reports.
# ------------------------------------------------------------

app = FastAPI(title="Mpepo Kitchen POS API")


# ---------- DATABASE INITIALIZATION ----------
@app.on_event("startup")
def on_startup():
    """
    Event triggered when the API starts.
    Ensures database + tables are created at startup.
    """
    init_db()


# ---------- PRODUCT ENDPOINTS ----------
@app.post("/products", response_model=schemas.ProductRead)
def create_product(product: schemas.ProductCreate, session: Session = Depends(get_session)):
    """
    Create a new product in the inventory.
    """
    return crud.create_product(session, product)


@app.get("/products", response_model=list[schemas.ProductRead])
def list_products(session: Session = Depends(get_session)):
    """
    List all products in the inventory.
    """
    return crud.get_products(session)


@app.get("/products/{product_id}", response_model=schemas.ProductRead)
def get_product(product_id: int, session: Session = Depends(get_session)):
    """
    Get details of a single product by ID.
    """
    product = crud.get_product(session, product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product


@app.put("/products/{product_id}", response_model=schemas.ProductRead)
def update_product(product_id: int, product: schemas.ProductCreate, session: Session = Depends(get_session)):
    """
    Update an existing product by ID.
    """
    updated = crud.update_product(session, product_id, product)
    if not updated:
        raise HTTPException(status_code=404, detail="Product not found")
    return updated


@app.delete("/products/{product_id}")
def delete_product(product_id: int, session: Session = Depends(get_session)):
    """
    Delete a product from the inventory by ID.
    """
    deleted = crud.delete_product(session, product_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"ok": True}


# ---------- SALES ENDPOINTS ----------
@app.post("/sales", response_model=schemas.SaleRead)
def create_sale(sale: schemas.SaleCreate, session: Session = Depends(get_session)):
    """
    Create a new sale transaction.
    """
    return crud.create_sale(session, sale)


@app.get("/sales", response_model=list[schemas.SaleRead])
def list_sales(session: Session = Depends(get_session)):
    """
    Get a list of all sales transactions.
    """
    return crud.get_sales(session)


@app.get("/sales/{sale_id}", response_model=schemas.SaleRead)
def get_sale(sale_id: int, session: Session = Depends(get_session)):
    """
    Get details of a specific sale by its ID.
    """
    sale = crud.get_sale(session, sale_id)
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")
    return sale


# ---------- INVOICE ENDPOINTS ----------
@app.post("/invoices/submit")
def submit_invoice(invoice: schemas.InvoicePayload, session: Session = Depends(get_session)):
    """
    Submit an invoice to the tax authority API and store its response in DB.
    """
    try:
        authority_response = tax_client.submit_invoice(invoice.dict())
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Invoice submission failed: {str(e)}")

    # Save invoice submission in DB
    db_invoice = models.Invoice(
        invoice_id=invoice.invoice_id,
        payload=invoice.dict(),
        submission_status="submitted",
        authority_response=authority_response,
    )
    session.add(db_invoice)
    session.commit()
    session.refresh(db_invoice)

    return {"status": "submitted", "authority_response": authority_response}


@app.get("/invoices/{invoice_id}")
def get_invoice_status(invoice_id: str, session: Session = Depends(get_session)):
    """
    Get invoice submission status and authority response by invoice_id.
    """
    invoice = crud.get_invoice_by_invoice_id(session, invoice_id)
    if not invoice:
        raise HTTPException(status_code=404, detail="Invoice not found")
    return {
        "invoice_id": invoice.invoice_id,
        "status": invoice.submission_status,
        "authority_response": invoice.authority_response,
        "created_at": invoice.created_at
    }


# ---------- REPORT ENDPOINTS ----------
@app.get("/reports/daily-sales")
def get_daily_sales_report(session: Session = Depends(get_session)):
    """
    Get daily sales summary (total revenue, subtotal, tax, etc.).
    """
    return crud.get_daily_sales_report(session)


@app.get("/reports/tax-summary")
def get_tax_summary_report(session: Session = Depends(get_session)):
    """
    Get tax collection summary across all transactions.
    """
    return crud.get_tax_summary_report(session)


@app.get("/reports/product-sales")
def get_product_sales_report(session: Session = Depends(get_session)):
    """
    Get detailed analysis of product sales.
    """
    return crud.get_product_sales_report(session)


# ---------- ROOT ENDPOINT ----------
@app.get("/")
def read_root():
    """
    Root endpoint - health check for API.
    """
    return {"message": "Welcome to Mpepo Kitchen POS API", "version": "1.0", "status": "active"}
