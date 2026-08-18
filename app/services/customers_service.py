from app import db
from app.models.customer import Customer


class CustomerService:
    @staticmethod
    def get_all_customers():
        return Customer.query.order_by(Customer.name).all()

    @staticmethod
    def get_customer_by_id(customer_id: int):
        return Customer.query.get(customer_id)

    @staticmethod
    def create_customer(name: str, phone: str, email: str, address: str, company: str, gst_number: str, credit_limit: float):
        customer = Customer(
            name=name,
            phone=phone,
            email=email,
            address=address,
            company=company,
            gst_number=gst_number,
            credit_limit=credit_limit,
        )
        db.session.add(customer)
        db.session.commit()
        return customer

    @staticmethod
    def update_customer(customer: Customer, **kwargs):
        for key, value in kwargs.items():
            setattr(customer, key, value)
        db.session.commit()
        return customer
