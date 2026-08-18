from datetime import date, timedelta
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models.product import Product

inventory_bp = Blueprint('inventory', __name__, template_folder='../templates/inventory')


@inventory_bp.route('/inventory')
@login_required
def inventory_index():
    products = Product.query.order_by(Product.name).all()
    today = date.today()
    expiring_soon = 0
    for product in products:
        if product.expiry_date:
            try:
                expiry_date = date.fromisoformat(product.expiry_date)
                if today <= expiry_date <= today + timedelta(days=30):
                    expiring_soon += 1
            except ValueError:
                pass

    total_products = len(products)
    low_stock_count = sum(1 for product in products if product.stock <= product.min_stock)
    max_stock_total = sum(product.max_stock for product in products)
    current_stock_total = sum(product.stock for product in products)
    in_stock_percent = 0
    if max_stock_total > 0:
        in_stock_percent = min(100, int(current_stock_total / max_stock_total * 100))

    return render_template(
        'inventory_list.html',
        products=products,
        user=current_user,
        total_products=total_products,
        low_stock_count=low_stock_count,
        expiring_soon=expiring_soon,
        in_stock_percent=in_stock_percent,
    )
