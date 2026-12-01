import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def load_app(module_name, file_path):
    spec = importlib.util.spec_from_file_location(
        module_name, ROOT / file_path
    )
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)
    return module.app


VULNERABLE_APP = load_app(
    "xss_vulnerable_app",
    "vulnerable-demo/app.py"
)

REMEDIATED_APP = load_app(
    "xss_remediated_app",
    "app.py"
)

PAYLOAD = "<script>alert('XSS demonstrated')</script>"


class ReflectedXSSTests(unittest.TestCase):

    def setUp(self):
        self.vulnerable = VULNERABLE_APP.test_client()
        self.remediated = REMEDIATED_APP.test_client()

    def test_vulnerable_homepage_loads(self):
        response = self.vulnerable.get("/")
        self.assertEqual(response.status_code, 200)

    def test_vulnerable_application_reflects_raw_script(self):
        response = self.vulnerable.get(
            "/", query_string={"q": PAYLOAD}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(PAYLOAD.encode(), response.data)

    def test_vulnerable_normal_search(self):
        response = self.vulnerable.get(
            "/", query_string={"q": "Donald"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Donald", response.data)

    def test_remediated_homepage_loads(self):
        response = self.remediated.get("/")
        self.assertEqual(response.status_code, 200)

    def test_remediated_application_escapes_script(self):
        response = self.remediated.get(
            "/", query_string={"q": PAYLOAD}
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotIn(PAYLOAD.encode(), response.data)
        self.assertIn(b"&lt;script&gt;", response.data)
        self.assertIn(b"&lt;/script&gt;", response.data)

    def test_remediated_normal_search(self):
        response = self.remediated.get(
            "/", query_string={"q": "Donald"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"Donald", response.data)


if __name__ == "__main__":
    unittest.main(verbosity=2)
