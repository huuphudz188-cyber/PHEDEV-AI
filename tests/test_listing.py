import tempfile
import unittest
from pathlib import Path
from unittest import mock

from phedev.agent.brain import is_listing_request
from phedev.tools import shell_list


class ListingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "dự án [1] 'x'"
        for name in ("root.py", "a/mid.py", "a/b/sâu nhất.txt", ".env",
                     "node_modules/x.js", ".ssh/config"):
            path = self.root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("x", "utf-8")
        self.expected = ["a/b/sâu nhất.txt", "a/mid.py", "root.py"]

    def test_listing(self):
        result = shell_list.list_files(self.root)
        self.assertEqual(result["files"], self.expected)

    def test_fallback_without_powershell(self):
        with mock.patch.object(shell_list.shutil, "which", return_value=None):
            result = shell_list.list_files(self.root)
        self.assertEqual(result["files"], self.expected)
        self.assertTrue(result["note"])

    def test_which_requests_list(self):
        for task in (". Read project directory and identify real source files.",
                     "đọc thư mục", "xem các file", "list all files"):
            self.assertTrue(is_listing_request(task), task)
        for task in ("phân tích các file trong thư mục", "fix bug in files",
                     "đọc file main.py", "xin chào", "create a folder"):
            self.assertFalse(is_listing_request(task), task)


if __name__ == "__main__":
    unittest.main()
