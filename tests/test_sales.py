import unittest

from app import create_app, db
from app.models.product import Product
from app.models.user import User
from app.services.sales_service import SalesService


class SalesRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def test_sales_history_requires_login(self):
        response = self.client.get('/sales')
        self.assertEqual(response.status_code, 302)

    def test_billing_page_requires_login(self):
        response = self.client.get('/billing')
        self.assertEqual(response.status_code, 302)


class InvoicePdfRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app('testing')
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()
        self.guest_client = self.app.test_client()

        with self.app.app_context():
            product = Product.query.first()
            user = User.query.first()
            sale = SalesService.create_sale(
                customer_id=None,
                customer_name='Invoice PDF Test',
                payment_method='Cash',
                discount=0,
                gst_rate=0,
                items=[f'{product.id}:1'],
            )
            self.sale_id = sale.id
            self.user_id = user.id

        with self.client.session_transaction() as session:
            session['_user_id'] = str(self.user_id)
            session['_fresh'] = True

    def test_invoice_pdf_requires_login(self):
        response = self.guest_client.get(f'/sales/{self.sale_id}/pdf')
        self.assertEqual(response.status_code, 302)

    def test_invoice_pdf_download(self):
        response = self.client.get(f'/sales/{self.sale_id}/pdf')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, 'application/pdf')
        self.assertTrue(response.data.startswith(b'%PDF'))
        self.assertIn('attachment;', response.headers['Content-Disposition'])

    def test_recent_transactions_pdf_download(self):
        response = self.client.get('/sales/recent-transactions.pdf')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, 'application/pdf')
        self.assertTrue(response.data.startswith(b'%PDF'))
        self.assertIn('attachment;', response.headers['Content-Disposition'])


if __name__ == '__main__':
    unittest.main()
