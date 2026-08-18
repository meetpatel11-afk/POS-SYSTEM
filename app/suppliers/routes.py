from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app.suppliers.forms import SupplierForm
from app.services.suppliers_service import SupplierService

suppliers_bp = Blueprint('suppliers', __name__, template_folder='../templates/suppliers')


@suppliers_bp.route('/suppliers')
@login_required
def suppliers_index():
    suppliers = SupplierService.get_all_suppliers()
    return render_template('supplier_list.html', suppliers=suppliers, user=current_user)


@suppliers_bp.route('/suppliers/add', methods=['GET', 'POST'])
@login_required
def suppliers_add():
    form = SupplierForm()
    if form.validate_on_submit():
        SupplierService.create_supplier(
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            company=form.company.data,
            gst_number=form.gst_number.data,
            credit_terms=form.credit_terms.data,
        )
        flash('Supplier added successfully.', 'success')
        return redirect(url_for('suppliers.suppliers_index'))

    return render_template('supplier_add.html', form=form, user=current_user)


@suppliers_bp.route('/suppliers/edit/<int:supplier_id>', methods=['GET', 'POST'])
@login_required
def suppliers_edit(supplier_id: int):
    supplier = SupplierService.get_supplier_by_id(supplier_id)
    if not supplier:
        flash('Supplier not found.', 'warning')
        return redirect(url_for('suppliers.suppliers_index'))

    form = SupplierForm(obj=supplier)
    if form.validate_on_submit():
        SupplierService.update_supplier(
            supplier,
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            company=form.company.data,
            gst_number=form.gst_number.data,
            credit_terms=form.credit_terms.data,
        )
        flash('Supplier updated successfully.', 'success')
        return redirect(url_for('suppliers.suppliers_index'))

    return render_template('supplier_edit.html', form=form, supplier=supplier, user=current_user)
