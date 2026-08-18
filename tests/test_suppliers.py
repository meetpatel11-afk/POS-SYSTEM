import unittest

from app import create_app


class SuppliersRouteTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app()
        self.app.config.update(TESTING=True)
        self.client = self.app.test_client()

    def test_suppliers_page_requires_login(self):
        response = self.client.get('/suppliers')
        self.assertEqual(response.status_code, 302)


if __name__ == '__main__':
    unittest.main()
