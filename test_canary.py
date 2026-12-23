import json
import pathlib
import unittest


class CanaryTest(unittest.TestCase):
    def test_static_canary_contract(self):
        root = pathlib.Path(__file__).parent
        data = json.loads((root / "canary.json").read_text())
        self.assertTrue(data["branch"])
        self.assertTrue(data["latestCommitSubject"])
        self.assertEqual(data["status"], "pipeline test passed")
        page = (root / "index.html").read_text()
        self.assertIn("canary.json", page)


if __name__ == "__main__":
    unittest.main()
