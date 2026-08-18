from app import db
from app.models.supplier import Supplier


class SupplierService:
    @staticmethod
    def get_all_suppliers():
        return Supplier.query.order_by(Supplier.name).all()

    @staticmethod
    def get_supplier_by_id(supplier_id: int):
        return Supplier.query.get(supplier_id)

    @staticmethod
    def create_supplier(name: str, phone: str, email: str, address: str, company: str, gst_number: str, credit_terms: str):
        supplier = Supplier(
            name=name,
            phone=phone,
            email=email,
            address=address,
            company=company,
            gst_number=gst_number,
            credit_terms=credit_terms,
        )
        db.session.add(supplier)
        db.session.commit()
        return supplier

    @staticmethod
    def update_supplier(supplier: Supplier, **kwargs):
        for key, value in kwargs.items():
            setattr(supplier, key, value)
        db.session.commit()
        return supplier
