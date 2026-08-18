from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app import db
from app.models.product import Product

products_bp = Blueprint('products', __name__, template_folder='../templates/products')


@products_bp.route('/products')
@login_required
def products_index():
    products = Product.query.order_by(Product.id.desc()).all()
    return render_template('product_list.html', products=products, user=current_user)


@products_bp.route('/products/add', methods=['GET', 'POST'])
@login_required
def products_add():
    if request.method == 'POST':
        product = Product(
            name=request.form.get('name', '').strip(),
            sku=request.form.get('sku', '').strip(),
            category=request.form.get('category', '').strip() or 'General',
            mrp=float(request.form.get('mrp', 0) or 0),
            stock=int(request.form.get('stock', 0) or 0),
            min_stock=int(request.form.get('min_stock', 5) or 5),
            max_stock=int(request.form.get('max_stock', 100) or 100),
            supplier=request.form.get('supplier', '').strip(),
            batch_no=request.form.get('batch_no', '').strip(),
            expiry_date=request.form.get('expiry_date', '').strip(),
            gst_rate=float(request.form.get('gst_rate', 0) or 0),
        )
        try:
            db.session.add(product)
            db.session.commit()
            flash('Product added successfully.', 'success')
            return redirect(url_for('products.products_index'))
        except Exception:
            db.session.rollback()
            flash('Unable to add product. Ensure SKU is unique and all required fields are valid.', 'danger')

    return render_template('product_add.html', user=current_user)
