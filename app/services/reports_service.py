from datetime import date, timedelta
from app.models.sale import Sale
from app.models.purchase import Purchase
from app import db


def month_label(year: int, month: int) -> str:
    return f'{year}-{month:02d}'


class ReportsService:
    @staticmethod
    def get_financial_summary():
        sales_total = db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).scalar()
        purchase_total = db.session.query(db.func.coalesce(db.func.sum(Purchase.total_amount), 0.0)).scalar()
        profit = sales_total - purchase_total
        return {
            'sales_total': sales_total,
            'purchase_total': purchase_total,
            'profit': profit,
            'sales_count': Sale.query.count(),
            'purchase_count': Purchase.query.count(),
            'today_sales': ReportsService.get_today_sales_total(),
            'monthly_sales': ReportsService.get_monthly_sales_total(),
            'yearly_sales': ReportsService.get_yearly_sales_total(),
        }

    @staticmethod
    def get_today_sales_total():
        today = date.today().isoformat()
        return db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).filter(db.func.date(Sale.created_at) == today).scalar()

    @staticmethod
    def get_monthly_sales_total():
        label = date.today().strftime('%Y-%m')
        return db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).filter(db.func.strftime('%Y-%m', Sale.created_at) == label).scalar()

    @staticmethod
    def get_yearly_sales_total():
        label = date.today().strftime('%Y')
        return db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0)).filter(db.func.strftime('%Y', Sale.created_at) == label).scalar()

    @staticmethod
    def get_sales_trend_by_day(days: int = 7):
        labels = []
        totals = []
        today = date.today()
        for offset in range(days - 1, -1, -1):
            day = today - timedelta(days=offset)
            labels.append(day.strftime('%Y-%m-%d'))
            totals.append(
                db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0))
                .filter(db.func.date(Sale.created_at) == day.isoformat())
                .scalar()
            )
        return {'labels': labels, 'totals': totals}

    @staticmethod
    def get_sales_trend_by_month(months: int = 12):
        labels = []
        month_keys = []
        today = date.today()
        year = today.year
        month = today.month
        for offset in range(months - 1, -1, -1):
            target_month = month - offset
            target_year = year
            while target_month <= 0:
                target_month += 12
                target_year -= 1
            month_key = month_label(target_year, target_month)
            month_keys.append(month_key)
            labels.append(date(target_year, target_month, 1).strftime('%b %Y'))

        start_year, start_month = map(int, month_keys[0].split('-'))
        start_date = date(start_year, start_month, 1)

        rows = (
            db.session.query(
                db.func.strftime('%Y-%m', Sale.created_at).label('month'),
                db.func.coalesce(db.func.sum(Sale.total_amount), 0.0).label('total'),
            )
            .filter(Sale.created_at >= start_date)
            .group_by('month')
            .all()
        )

        totals_by_month = {row.month: float(row.total) for row in rows}
        totals = [totals_by_month.get(month_key, 0.0) for month_key in month_keys]
        return {'labels': labels, 'totals': totals}

    @staticmethod
    def get_sales_trend_by_year(years: int = 5):
        labels = []
        totals = []
        current_year = date.today().year
        for year in range(current_year - years + 1, current_year + 1):
            labels.append(str(year))
            totals.append(
                db.session.query(db.func.coalesce(db.func.sum(Sale.total_amount), 0.0))
                .filter(db.func.strftime('%Y', Sale.created_at) == str(year))
                .scalar()
            )
        return {'labels': labels, 'totals': totals}

    @staticmethod
    def get_recent_sales(limit: int = 5):
        return Sale.query.order_by(Sale.created_at.desc()).limit(limit).all()

    @staticmethod
    def get_recent_purchases(limit: int = 5):
        return Purchase.query.order_by(Purchase.created_at.desc()).limit(limit).all()
