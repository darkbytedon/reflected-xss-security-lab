import unittest
from app import app


class XSSTests(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_homepage_loads(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_normal_search(self):
        response = self.client.get("/?q=Donald")
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Donald", response.data)

    def test_script_is_not_executable(self):
        payload = "<script>alert('XSS demonstrated')</script>"
        response = self.client.get("/", query_string={"q": payload})

        self.assertEqual(response.status_code, 200)
        self.assertNotIn(b"<script>", response.data)
        self.assertIn(b"&lt;script&gt;", response.data)


if __name__ == "__main__":
    unittest.main()