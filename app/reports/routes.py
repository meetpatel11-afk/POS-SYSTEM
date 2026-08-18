from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.services.reports_service import ReportsService

reports_bp = Blueprint('reports', __name__, template_folder='../templates/reports')


@reports_bp.route('/reports')
@login_required
def reports_index():
    summary = ReportsService.get_financial_summary()
    sales = ReportsService.get_recent_sales()
    purchases = ReportsService.get_recent_purchases()
    sales_by_day = ReportsService.get_sales_trend_by_day(days=30)
    sales_by_month = ReportsService.get_sales_trend_by_month(months=12)
    sales_by_year = ReportsService.get_sales_trend_by_year(years=10)
    return render_template(
        'reports_dashboard.html',
        summary=summary,
        sales=sales,
        purchases=purchases,
        sales_by_day=sales_by_day,
        sales_by_month=sales_by_month,
        sales_by_year=sales_by_year,
        user=current_user,
    )
