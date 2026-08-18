from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app.customers.forms import CustomerForm
from app.services.customers_service import CustomerService

customers_bp = Blueprint('customers', __name__, template_folder='../templates/customers')


@customers_bp.route('/customers')
@login_required
def customers_index():
    customers = CustomerService.get_all_customers()
    return render_template('customer_list.html', customers=customers, user=current_user)


@customers_bp.route('/customers/add', methods=['GET', 'POST'])
@login_required
def customers_add():
    form = CustomerForm()
    if form.validate_on_submit():
        CustomerService.create_customer(
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            company=form.company.data,
            gst_number=form.gst_number.data,
            credit_limit=form.credit_limit.data,
        )
        flash('Customer added successfully.', 'success')
        return redirect(url_for('customers.customers_index'))

    return render_template('customer_add.html', form=form, user=current_user)


@customers_bp.route('/customers/edit/<int:customer_id>', methods=['GET', 'POST'])
@login_required
def customers_edit(customer_id: int):
    customer = CustomerService.get_customer_by_id(customer_id)
    if not customer:
        flash('Customer not found.', 'warning')
        return redirect(url_for('customers.customers_index'))

    form = CustomerForm(obj=customer)
    if form.validate_on_submit():
        CustomerService.update_customer(
            customer,
            name=form.name.data,
            phone=form.phone.data,
            email=form.email.data,
            address=form.address.data,
            company=form.company.data,
            gst_number=form.gst_number.data,
            credit_limit=form.credit_limit.data,
        )
        flash('Customer updated successfully.', 'success')
        return redirect(url_for('customers.customers_index'))

    return render_template('customer_edit.html', form=form, customer=customer, user=current_user)
