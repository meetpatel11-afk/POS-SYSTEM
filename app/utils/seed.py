from app import db
from app.models.user import User
from app.models.product import Product
from werkzeug.security import generate_password_hash


def seed_default_admin() -> None:
    admin_user = User.query.filter_by(username='admin').first()
    if not admin_user:
        admin_user = User(
            username='admin',
            email='admin@bhavaniagro.com',
            full_name='Bhavani Admin',
            password_hash=generate_password_hash('admin123'),
            role='admin',
        )
        db.session.add(admin_user)
        db.session.commit()

    sample_products = [
        {
            'name': 'Gas Cylinder Demo Unit',
            'sku': 'GAS-DEMO-01',
            'category': 'Gas',
            'mrp': 1250.00,
            'stock': 15,
            'min_stock': 2,
            'max_stock': 50,
            'supplier': 'Demo Gas Supplier',
            'batch_no': 'GAS2026A',
            'expiry_date': '2028-12-31',
            'gst_rate': 18.0,
        },
        {
            'name': 'Fertilizer 20kg Pack',
            'sku': 'FERT-2026-01',
            'category': 'Fertilizer',
            'mrp': 560.00,
            'stock': 45,
            'min_stock': 10,
            'max_stock': 100,
            'supplier': 'Green Grow Inc.',
            'batch_no': 'FG-2201',
            'expiry_date': '2027-12-10',
            'gst_rate': 5.0,
        },
        {
            'name': 'Premium Seed Pack',
            'sku': 'SEED-2026-08',
            'category': 'Seeds',
            'mrp': 120.00,
            'stock': 8,
            'min_stock': 5,
            'max_stock': 40,
            'supplier': 'Seed World',
            'batch_no': 'SD-2210',
            'expiry_date': '2026-09-18',
            'gst_rate': 5.0,
        },
        {
            'name': 'Pesticide Spray',
            'sku': 'PEST-2026-04',
            'category': 'Crop Care',
            'mrp': 360.00,
            'stock': 18,
            'min_stock': 5,
            'max_stock': 60,
            'supplier': 'CropSafe Labs',
            'batch_no': 'PC-2245',
            'expiry_date': '2026-11-04',
            'gst_rate': 12.0,
        },
        {
            'name': 'Organic Soil Conditioner',
            'sku': 'SOIL-2026-11',
            'category': 'Soil',
            'mrp': 450.00,
            'stock': 32,
            'min_stock': 8,
            'max_stock': 80,
            'supplier': 'EarthCare Supplies',
            'batch_no': 'SC-2309',
            'expiry_date': '2028-03-15',
            'gst_rate': 5.0,
        },
    ]

    for item in sample_products:
        if not Product.query.filter_by(sku=item['sku']).first():
            db.session.add(Product(**item))

    db.session.commit()
