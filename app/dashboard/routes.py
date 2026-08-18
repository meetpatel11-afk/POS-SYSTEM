from datetime import date
from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app import db
from app.models.product import Product
from app.models.purchase import Purchase
from app.models.sale import Sale

dashboard_bp = Blueprint('dashboard', __name__, template_folder='../templates/dashboard')


@dashboard_bp.route('/')
@dashboard_bp.route('/dashboard')
@login_required
def index():
    today = date.today().isoformat()
    today_sales = db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).filter(db.func.date(Sale.created_at) == today).scalar()
    today_purchases = db.session.query(db.func.coalesce(db.func.sum(Purchase.total_amount), 0.0)).filter(db.func.date(Purchase.created_at) == today).scalar()
    total_sales = db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).scalar()
    total_purchases = db.session.query(db.func.coalesce(db.func.sum(Purchase.total_amount), 0.0)).scalar()
    inventory_value = db.session.query(db.func.coalesce(db.func.sum(Product.mrp * Product.stock), 0.0)).scalar()
    total_transactions = Sale.query.count()
    recent_transactions = Sale.query.order_by(Sale.created_at.desc()).limit(5).all()

    return render_template(
        'dashboard.html',
        user=current_user,
        today_sales=today_sales,
        today_purchases=today_purchases,
        profit=total_sales - total_purchases,
        inventory_value=inventory_value,
        total_transactions=total_transactions,
        recent_transactions=recent_transactions,
    )
