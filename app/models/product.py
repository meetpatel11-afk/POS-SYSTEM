from app import db


class Product(db.Model):
    __tablename__ = 'products'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(140), nullable=False)
    sku = db.Column(db.String(80), unique=True, nullable=False)
    category = db.Column(db.String(80), nullable=False, default='General')
    mrp = db.Column(db.Float, nullable=False, default=0.0)
    stock = db.Column(db.Integer, nullable=False, default=0)
    min_stock = db.Column(db.Integer, nullable=False, default=5)
    max_stock = db.Column(db.Integer, nullable=False, default=100)
    supplier = db.Column(db.String(120), nullable=True)
    batch_no = db.Column(db.String(80), nullable=True)
    expiry_date = db.Column(db.String(30), nullable=True)
    gst_rate = db.Column(db.Float, nullable=False, default=0.0)
    is_active = db.Column(db.Boolean, default=True)

    def __repr__(self) -> str:
        return f'<Product {self.name}>'
