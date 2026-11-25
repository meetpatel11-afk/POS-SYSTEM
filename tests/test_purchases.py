import unittest

from app import create_app, db
from app.models.product import Product
from app.models.purchase import Purchase
from app.models.user import User


class PurchaseFlowTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

        with self.app.app_context():
            product = Product.query.first()
            user = User.query.first()
            self.product_id = product.id
            self.initial_stock = product.stock
            self.unit_price = product.mrp
            self.user_id = user.id

        with self.client.session_transaction() as session:
            session['_user_id'] = str(self.user_id)
            session['_fresh'] = True

    def _create_purchase(self, quantity=2):
        return self.client.post('/purchase/new', data={
            'supplier_id': '',
            'payment_method': 'Cash',
            'discount': '0',
            'gst_rate': '0',
            'items[]': [f'{self.product_id}:{quantity}'],
        })

    def test_new_purchase_form_contains_matching_submit_target(self):
        response = self.client.get('/purchase/new')
        html = response.data.decode()
        self.assertEqual(response.status_code, 200)
        self.assertIn('id="purchaseForm"', html)
        self.assertIn('form="purchaseForm"', html)

    def test_new_purchase_creates_order_and_updates_stock(self):
        response = self._create_purchase(2)
        self.assertEqual(response.status_code, 302)

        with self.app.app_context():
            purchase = Purchase.query.order_by(Purchase.id.desc()).first()
            self.assertIsNotNone(purchase)
            self.assertEqual(len(purchase.items), 1)
            product = db.session.get(Product, self.product_id)
            self.assertEqual(product.stock, self.initial_stock + 2)

    def test_dashboard_shows_todays_purchase(self):
        self._create_purchase(2)
        response = self.client.get('/dashboard')
        self.assertEqual(response.status_code, 200)
        self.assertIn(f'{self.unit_price * 2:.2f}', response.data.decode())


if __name__ == '__main__':
    unittest.main()
