import json
from http.server import ThreadingHTTPServer
import threading
import unittest
from urllib.error import HTTPError
from urllib.request import urlopen

from app import ServiceHandler


class ServiceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), ServiceHandler)
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_health_endpoint_reports_ok(self):
        with urlopen(f"{self.base_url}/healthz") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.load(response), {"status": "ok"})

    def test_hello_endpoint_uses_name(self):
        with urlopen(f"{self.base_url}/api/hello?name=Ada") as response:
            self.assertEqual(response.status, 200)
            self.assertEqual(json.load(response), {"message": "Hello, Ada!"})

    def test_hello_endpoint_rejects_empty_name(self):
        with self.assertRaises(HTTPError) as error:
            urlopen(f"{self.base_url}/api/hello?name=")
        self.assertEqual(error.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
