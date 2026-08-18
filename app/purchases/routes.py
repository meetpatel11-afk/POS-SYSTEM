from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app.models.product import Product
from app.models.supplier import Supplier
from app.services.purchase_service import PurchaseService

purchase_bp = Blueprint('purchase', __name__, template_folder='../templates/purchases')


@purchase_bp.route('/purchase')
@login_required
def purchase_history():
    purchases = PurchaseService.get_recent_purchases()
    return render_template('purchase_history.html', purchases=purchases, user=current_user)


@purchase_bp.route('/purchase/new', methods=['GET', 'POST'])
@login_required
def purchase_new():
    products = Product.query.order_by(Product.name).all()
    suppliers = Supplier.query.order_by(Supplier.name).all()

    if request.method == 'POST':
        purchase = PurchaseService.create_purchase(
            supplier_id=request.form.get('supplier_id'),
            payment_method=request.form.get('payment_method'),
            discount=float(request.form.get('discount', 0) or 0),
            gst_rate=float(request.form.get('gst_rate', 0) or 0),
            items=request.form.getlist('items[]'),
        )

        if purchase:
            flash('Purchase order created successfully.', 'success')
            return redirect(url_for('purchase.purchase_history'))

        flash('Unable to create the purchase order. Verify product quantities and try again.', 'danger')

    return render_template('purchase_form.html', products=products, suppliers=suppliers, user=current_user)
