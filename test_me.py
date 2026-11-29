"""Проверка совместимости ответа /me со старым клиентом."""
import json
import os
import time
import unittest
from urllib.error import HTTPError, URLError
from urllib.request import urlopen


class MeContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        address = "http://app:%s/me" % os.environ["APP_PORT"]
        for attempt in range(15):
            try:
                with urlopen(address, timeout=2) as response:
                    cls.data = json.load(response)
                break
            except HTTPError:
                raise
            except (URLError, TimeoutError):
                if attempt == 14:
                    raise
                time.sleep(1)
        print(json.dumps(cls.data, ensure_ascii=False), flush=True)

    def test_marker(self):
        self.assertIn("marker", self.data)
        self.assertEqual(self.data["marker"], "imagelab")

    def test_identity(self):
        self.assertEqual(self.data["student"], "Шепшелий Богдан")
        self.assertEqual(self.data["group"], "БИСТ-23-ПО-1")


if __name__ == "__main__":
    unittest.main(verbosity=2)
