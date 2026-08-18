import os
from flask import Flask
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
from config import config


db = SQLAlchemy()
migrate = Migrate()
login_manager = LoginManager()
login_manager.login_view = 'auth.login'
login_manager.login_message_category = 'info'


def _ensure_sales_customer_name_column() -> None:
    if db.engine.dialect.name != 'sqlite':
        return

    with db.engine.begin() as conn:
        result = conn.execute(text('PRAGMA table_info(sales)')).all()
        columns = [row[1] for row in result]
        if 'customer_name' not in columns:
            conn.execute(text('ALTER TABLE sales ADD COLUMN customer_name VARCHAR(128)'))


def create_app(config_name: str | None = None) -> Flask:
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config.get(config_name or 'default'))

    os.makedirs(app.instance_path, exist_ok=True)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    from app.auth.routes import auth_bp
    from app.dashboard.routes import dashboard_bp
    from app.inventory.routes import inventory_bp
    from app.products.routes import products_bp
    from app.customers.routes import customers_bp
    from app.suppliers.routes import suppliers_bp
    from app.sales.routes import sales_bp
    from app.purchases.routes import purchase_bp
    from app.reports.routes import reports_bp
    from app.settings.routes import settings_bp
    from app.models.user import User
    from app.models.product import Product
    from app.models.customer import Customer
    from app.models.supplier import Supplier
    from app.models.sale import Sale
    from app.models.sale_item import SaleItem
    from app.models.purchase import Purchase
    from app.models.purchase_item import PurchaseItem
    from app.utils.seed import seed_default_admin

    app.register_blueprint(auth_bp, url_prefix='')
    app.register_blueprint(dashboard_bp, url_prefix='')
    app.register_blueprint(inventory_bp, url_prefix='')
    app.register_blueprint(products_bp, url_prefix='')
    app.register_blueprint(customers_bp, url_prefix='')
    app.register_blueprint(suppliers_bp, url_prefix='')
    app.register_blueprint(sales_bp, url_prefix='')
    app.register_blueprint(reports_bp, url_prefix='')
    app.register_blueprint(purchase_bp, url_prefix='')
    app.register_blueprint(settings_bp, url_prefix='')

    with app.app_context():
        db.create_all()
        _ensure_sales_customer_name_column()
        seed_default_admin()

    @app.context_processor
    def inject_globals():
        return {
            'app_name': 'Bhavani Agro POS',
            'current_year': 2026,
        }

    @login_manager.user_loader
    def load_user(user_id: str):
        return User.query.get(int(user_id))

    return app
