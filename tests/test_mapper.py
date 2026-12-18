import tempfile
import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from local_mapper import map_python_symbols  # noqa


class TestMapper(unittest.TestCase):
    def test_extracts_functions_and_classes(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.py"
            p.write_text("class Engine:\n    pass\n\ndef run():\n    return 1\n", encoding="utf-8")
            res = map_python_symbols(p)
            self.assertEqual(res["classes"], ["Engine"])
            self.assertEqual(res["functions"], ["run"])


if __name__ == "__main__":
    unittest.main()
