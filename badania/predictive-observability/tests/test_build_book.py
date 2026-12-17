"""Cross-platform publication-manifest byte semantics."""
import importlib.util
import tempfile
import unittest
from pathlib import Path


TOOL = Path(__file__).resolve().parents[1] / "tools" / "build_book.py"
SPEC = importlib.util.spec_from_file_location("build_book", TOOL)
BUILD_BOOK = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(BUILD_BOOK)


class CanonicalBytes(unittest.TestCase):
    def test_utf8_newlines_are_checkout_independent(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.txt"
            path.write_bytes(b"alpha\r\nbeta\r")
            self.assertEqual(BUILD_BOOK.canonical_bytes(path), b"alpha\nbeta\n")
            self.assertEqual(
                BUILD_BOOK.digest(BUILD_BOOK.canonical_bytes(path)),
                BUILD_BOOK.digest(b"alpha\nbeta\n"),
            )

    def test_non_utf8_payload_is_not_rewritten(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "sample.bin"
            payload = b"\xff\r\n\x00"
            path.write_bytes(payload)
            self.assertEqual(BUILD_BOOK.canonical_bytes(path), payload)


if __name__ == "__main__":
    unittest.main()