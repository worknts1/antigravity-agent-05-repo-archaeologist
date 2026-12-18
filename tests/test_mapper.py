import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from local_mapper import map_python_symbols, map_ts_symbols, scan_repository, write_repo_map  # noqa


class TestMapper(unittest.TestCase):
    def test_extracts_python_and_typescript_symbols_and_writes_map(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            py = root / "sample.py"
            py.write_text("class Engine:\n    pass\n\ndef run():\n    return 1\n", encoding="utf-8")
            ts = root / "api.ts"
            ts.write_text("export async function GET() { return null; }\nexport const VERSION = 1;\n", encoding="utf-8")

            py_info = map_python_symbols(py)
            self.assertEqual(py_info["classes"], ["Engine"])
            self.assertEqual(py_info["functions"], ["run"])

            ts_info = map_ts_symbols(ts)
            self.assertEqual(ts_info["exports"], ["GET", "VERSION"])

            out_md = root / "REPO_MAP.md"
            entries = write_repo_map(root, out_md)
            self.assertEqual(len(entries), 2)
            md_text = out_md.read_text(encoding="utf-8")
            self.assertIn("Engine, run", md_text)
            self.assertIn("GET, VERSION", md_text)


if __name__ == "__main__":
    unittest.main()
