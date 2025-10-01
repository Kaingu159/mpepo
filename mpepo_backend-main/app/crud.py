from sqlmodel import Session, select, func
from datetime import date
from . import models, schemas

# -------- PRODUCT CRUD --------
def create_product(session: Session, product: schemas.ProductCreate):
    db_product = models.Product(**product.dict())
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product


def get_products(session: Session):
    return session.exec(select(models.Product)).all()


def get_product(session: Session, product_id: int):
    return session.get(models.Product, product_id)


def update_product(session: Session, product_id: int, product: schemas.ProductCreate):
    db_product = session.get(models.Product, product_id)
    if not db_product:
        return None
    for key, value in product.dict().items():
        setattr(db_product, key, value)
    session.add(db_product)
    session.commit()
    session.refresh(db_product)
    return db_product


def delete_product(session: Session, product_id: int):
    db_product = session.get(models.Product, product_id)
    if not db_product:
        return None
    session.delete(db_product)
    session.commit()
    return db_product


# -------- SALES CRUD --------
def create_sale(session: Session, sale: schemas.SaleCreate):
    """
    Create a new sale transaction.
    - Deducts stock quantities.
    - Computes line totals, subtotal, tax, and total.
    """
    sale_items = []
    subtotal = 0.0
    total_tax = 0.0

    for item in sale.items:
        # Fetch product from DB
        db_product = session.get(models.Product, item.product_id)
        if not db_product:
            raise ValueError(f"Product with ID {item.product_id} not found")

        # Check stock
        if db_product.stock < item.quantity:
            raise ValueError(f"Insufficient stock for product {db_product.name}")

        # Deduct stock
        db_product.stock -= item.quantity
        session.add(db_product)

        # Calculate line totals
        line_subtotal = item.price * item.quantity
        line_tax = line_subtotal * item.tax_rate
        line_total = line_subtotal + line_tax

        subtotal += line_subtotal
        total_tax += line_tax

        sale_items.append(
            schemas.SaleItem(
                product_id=item.product_id,
                name=db_product.name,
                quantity=item.quantity,
                price=item.price,
                tax_rate=item.tax_rate,
                line_subtotal=line_subtotal,
                line_tax=line_tax,
                line_total=line_total
            )
        )

    total = subtotal + total_tax

    # Create Sale record
    db_sale = models.Sale(
        sale_ref=sale.sale_ref,
        items=[item.dict() for item in sale_items],  # Store as JSON
        subtotal=subtotal,
        tax=total_tax,
        total=total
    )
    session.add(db_sale)
    session.commit()
    session.refresh(db_sale)

    return db_sale


def get_sales(session: Session):
    return session.exec(select(models.Sale).order_by(models.Sale.created_at.desc())).all()


def get_sale(session: Session, sale_id: int):
    return session.get(models.Sale, sale_id)


def get_sales_by_date(session: Session, target_date: date):
    return session.exec(
        select(models.Sale).where(
            func.date(models.Sale.created_at) == target_date
        )
    ).all()


# -------- INVOICE CRUD --------
def get_invoice_by_invoice_id(session: Session, invoice_id: str):
    statement = select(models.Invoice).where(models.Invoice.invoice_id == invoice_id)
    return session.exec(statement).first()


def get_invoices(session: Session):
    return session.exec(select(models.Invoice).order_by(models.Invoice.created_at.desc())).all()


# -------- REPORTS CRUD --------
def get_daily_sales_report(session: Session):
    today = date.today()
    today_sales = get_sales_by_date(session, today)

    total_sales = len(today_sales)
    total_revenue = sum(sale.total for sale in today_sales)
    total_tax = sum(sale.tax for sale in today_sales)
    total_subtotal = sum(sale.subtotal for sale in today_sales)

    return {
        "date": today.isoformat(),
        "total_sales": total_sales,
        "total_revenue": total_revenue,
        "total_tax": total_tax,
        "total_subtotal": total_subtotal,
        "sales": [
            {
                "sale_ref": sale.sale_ref,
                "total": sale.total,
                "tax": sale.tax,
                "subtotal": sale.subtotal,
                "items": sale.items,
                "created_at": sale.created_at
            } for sale in today_sales
        ]
    }


def get_tax_summary_report(session: Session):
    all_sales = session.exec(select(models.Sale)).all()

    total_tax_collected = sum(sale.tax for sale in all_sales)
    total_sales_amount = sum(sale.total for sale in all_sales)
    total_before_tax = sum(sale.subtotal for sale in all_sales)

    tax_breakdown = {
        "16%_VAT": {
            "tax_rate": 0.16,
            "tax_amount": total_tax_collected,
            "taxable_amount": total_before_tax
        }
    }

    return {
        "total_tax_collected": total_tax_collected,
        "total_sales_amount": total_sales_amount,
        "total_before_tax": total_before_tax,
        "tax_breakdown": tax_breakdown,
        "total_transactions": len(all_sales)
    }


def get_product_sales_report(session: Session):
    all_sales = session.exec(select(models.Sale)).all()
    product_stats = {}

    for sale in all_sales:
        if sale.items:  # sale.items is a JSON field
            for item in sale.items:
                product_name = item.get('name', 'Unknown')
                quantity = item.get('quantity', 0)
                price = item.get('price', 0)

                if product_name not in product_stats:
                    product_stats[product_name] = {
                        'total_quantity_sold': 0,
                        'total_revenue': 0,
                        'times_ordered': 0
                    }

                product_stats[product_name]['total_quantity_sold'] += quantity
                product_stats[product_name]['total_revenue'] += (quantity * price)
                product_stats[product_name]['times_ordered'] += 1

    return {
        "product_analysis": product_stats,
        "total_products_analyzed": len(product_stats)
    }
