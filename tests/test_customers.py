import unittest

from app import create_app


class CustomersRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def test_customers_page_requires_login(self):
        response = self.client.get('/customers')
        self.assertEqual(response.status_code, 302)


if __name__ == '__main__':
    unittest.main()
