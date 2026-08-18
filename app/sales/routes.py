from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app.services.sales_service import SalesService
from app.models.product import Product
from app.models.customer import Customer

sales_bp = Blueprint('sales', __name__, template_folder='../templates/sales')


@sales_bp.route('/sales')
@login_required
def sales_index():
    transactions = SalesService.get_recent_sales()
    return render_template('sales_history.html', transactions=transactions, user=current_user)


@sales_bp.route('/sales/<int:sale_id>')
@login_required
def sale_detail(sale_id: int):
    sale = SalesService.get_sale_by_id(sale_id)
    if not sale:
        flash('Sale invoice not found.', 'warning')
        return redirect(url_for('sales.sales_index'))
    return render_template('sale_detail.html', sale=sale, user=current_user)


@sales_bp.route('/billing', methods=['GET', 'POST'])
@login_required
def billing():
    products = Product.query.filter(Product.stock > 0).all()
    customers = Customer.query.order_by(Customer.name).all()
    if request.method == 'POST':
        sale = SalesService.create_sale(
            customer_id=request.form.get('customer_id'),
            customer_name=request.form.get('customer_name', '').strip(),
            payment_method=request.form.get('payment_method'),
            discount=float(request.form.get('discount', 0) or 0),
            gst_rate=float(request.form.get('gst_rate', 0) or 0),
            items=request.form.getlist('items[]'),
        )
        if sale:
            flash('Invoice created successfully.', 'success')
            return redirect(url_for('sales.sales_index'))
        flash('Something went wrong while creating the sale.', 'danger')

    return render_template('billing.html', products=products, customers=customers, user=current_user)
