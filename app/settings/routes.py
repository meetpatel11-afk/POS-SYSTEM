from flask import Blueprint, redirect, render_template, request, url_for, flash
from flask_login import login_required, current_user
from app.models.user import User
from app import db

settings_bp = Blueprint('settings', __name__, template_folder='../templates/settings')


@settings_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings_index():
    user = current_user
    if request.method == 'POST':
        user.full_name = request.form.get('full_name', user.full_name).strip()
        user.email = request.form.get('email', user.email).strip()
        db.session.commit()
        flash('Settings updated successfully.', 'success')
        return redirect(url_for('settings.settings_index'))

    return render_template('settings.html', user=user)
