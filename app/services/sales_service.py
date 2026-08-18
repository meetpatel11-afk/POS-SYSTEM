from datetime import datetime
from uuid import uuid4
from app import db
from app.models.sale import Sale
from app.models.sale_item import SaleItem
from app.models.product import Product


class SalesService:
    @staticmethod
    def get_recent_sales(limit: int = 12):
        return Sale.query.order_by(Sale.created_at.desc()).limit(limit).all()

    @staticmethod
    def get_sale_by_id(sale_id: int):
        return Sale.query.get(sale_id)

    @staticmethod
    def create_sale(customer_id: str | None, customer_name: str, payment_method: str, discount: float, gst_rate: float, items: list[str]):
        if not items:
            return None

        invoice_number = f'INV-{uuid4().hex[:8].upper()}'
        total_before_tax = 0.0
        sale_items = []

        for item_payload in items:
            try:
                product_id, quantity = item_payload.split(':', 1)
                product = Product.query.get(int(product_id))
                quantity = int(quantity)
            except (ValueError, TypeError):
                continue

            if not product or quantity <= 0 or product.stock < quantity:
                continue

            unit_price = product.mrp
            item_total = unit_price * quantity
            total_before_tax += item_total
            sale_items.append((product, quantity, unit_price, item_total))

        if not sale_items:
            return None

        gst_amount = total_before_tax * gst_rate / 100.0
        total_amount = total_before_tax + gst_amount - discount
        sale = Sale(
            invoice_number=invoice_number,
            customer_id=int(customer_id) if customer_id else None,
            customer_name=customer_name or None,
            total_amount=total_amount,
            discount=discount,
            gst_amount=gst_amount,
            payment_method=payment_method,
            created_at=datetime.utcnow(),
        )

        db.session.add(sale)
        db.session.flush()

        for product, quantity, unit_price, item_total in sale_items:
            sale_item = SaleItem(
                sale_id=sale.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=unit_price,
                total_price=item_total,
            )
            product.stock -= quantity
            db.session.add(sale_item)

        db.session.commit()
        return sale
