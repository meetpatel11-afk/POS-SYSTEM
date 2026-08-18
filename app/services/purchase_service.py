from datetime import datetime
from uuid import uuid4
from app import db
from app.models.purchase import Purchase
from app.models.purchase_item import PurchaseItem
from app.models.product import Product


class PurchaseService:
    @staticmethod
    def get_recent_purchases(limit: int = 12):
        return Purchase.query.order_by(Purchase.created_at.desc()).limit(limit).all()

    @staticmethod
    def create_purchase(supplier_id: str | None, payment_method: str, discount: float, gst_rate: float, items: list[str]):
        if not items:
            return None

        order_number = f'PO-{uuid4().hex[:8].upper()}'
        total_before_tax = 0.0
        purchase_items = []

        for item_payload in items:
            try:
                product_id, quantity = item_payload.split(':', 1)
                product = Product.query.get(int(product_id))
                quantity = int(quantity)
            except (ValueError, TypeError):
                continue

            if not product or quantity <= 0:
                continue

            unit_price = product.mrp
            item_total = unit_price * quantity
            total_before_tax += item_total
            purchase_items.append((product, quantity, unit_price, item_total))

        if not purchase_items:
            return None

        gst_amount = total_before_tax * gst_rate / 100.0
        total_amount = total_before_tax + gst_amount - discount

        purchase = Purchase(
            order_number=order_number,
            supplier_id=int(supplier_id) if supplier_id else None,
            total_amount=total_amount,
            discount=discount,
            gst_amount=gst_amount,
            payment_method=payment_method,
            created_at=datetime.utcnow(),
        )

        db.session.add(purchase)
        db.session.flush()

        for product, quantity, unit_price, item_total in purchase_items:
            purchase_item = PurchaseItem(
                purchase_id=purchase.id,
                product_id=product.id,
                quantity=quantity,
                unit_price=unit_price,
                total_price=item_total,
            )
            product.stock += quantity
            db.session.add(purchase_item)

        db.session.commit()
        return purchase
