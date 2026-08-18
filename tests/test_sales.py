import unittest

from app import create_app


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


if __name__ == '__main__':
    unittest.main()
