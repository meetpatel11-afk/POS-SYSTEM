from app import db


class Customer(db.Model):
    __tablename__ = 'customers'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(140), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    email = db.Column(db.String(120), nullable=True)
    address = db.Column(db.String(255), nullable=True)
    company = db.Column(db.String(120), nullable=True)
    gst_number = db.Column(db.String(50), nullable=True)
    credit_limit = db.Column(db.Float, default=0.0)
    balance = db.Column(db.Float, default=0.0)
    active = db.Column(db.Boolean, default=True)

    def __repr__(self) -> str:
        return f'<Customer {self.name}>'
