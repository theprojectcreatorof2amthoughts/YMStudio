import tempfile
import unittest
from pathlib import Path
from check_legacy import find_legacy

class LegacySyntaxGuardTests(unittest.TestCase):
    def scan(self, source):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.hlypp"
            path.write_text(source, encoding="utf-8")
            return find_legacy([str(path)])

    def test_rejects_retired_void(self):
        self.assertIn("use funemp", self.scan("void\n"))

    def test_rejects_old_output(self):
        self.assertTrue(self.scan('writescrn >^ "old"'))

    def test_rejects_legacy_identifier(self):
        self.assertTrue(self.scan("Y_old_api()"))

    def test_allows_header_scope_define(self):
        self.assertEqual([], self.scan("define module_init()\n    give yes\ndone\n"))

    def test_allows_funemp(self):
        self.assertEqual([], self.scan("funemp\n"))

if __name__ == "__main__":
    unittest.main()
