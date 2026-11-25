import re

from flask import Blueprint, Response, flash, redirect, render_template, request, url_for
from flask_login import current_user, login_required
from app.services.invoice_service import build_invoice_pdf, build_recent_sales_pdf
from app.services.sales_service import SalesService
from app.models.product import Product
from app.models.customer import Customer

sales_bp = Blueprint('sales', __name__, template_folder='../templates/sales')


def _invoice_filename(invoice_number: str) -> str:
    return re.sub(r'[^A-Za-z0-9_-]+', '_', invoice_number).strip('_') or 'invoice'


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


@sales_bp.route('/sales/<int:sale_id>/pdf')
@login_required
def sale_invoice_pdf(sale_id: int):
    sale = SalesService.get_sale_by_id(sale_id)
    if not sale:
        flash('Sale invoice not found.', 'warning')
        return redirect(url_for('sales.sales_index'))

    pdf = build_invoice_pdf(sale)
    filename = f'{_invoice_filename(sale.invoice_number)}.pdf'
    return Response(
        pdf.getvalue(),
        mimetype='application/pdf',
        headers={'Content-Disposition': f'attachment; filename="{filename}"'},
    )


@sales_bp.route('/sales/recent-transactions.pdf')
@login_required
def recent_transactions_pdf():
    sales = SalesService.get_recent_sales()
    pdf = build_recent_sales_pdf(sales)
    return Response(
        pdf.getvalue(),
        mimetype='application/pdf',
        headers={'Content-Disposition': 'attachment; filename="recent-transactions.pdf"'},
    )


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
