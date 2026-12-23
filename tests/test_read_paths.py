import os
import tempfile
import unittest
from pathlib import Path

from phedev.agent.brain import read_directory
from phedev.tools.workspace import ProjectTools, ToolError


class ReadPathTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.proj = self.base / "proj"
        for name, text in {
            "proj/root.py": "r = 1\n",
            "proj/a/mid.py": "m = 1\n",
            "proj/a/b/deep.py": "d = 1\n",
            "proj/.env": "SECRET=1\n",
            "proj/.ssh/config": "x\n",
            "outside.txt": "ngoai\n",
        }.items():
            path = self.base / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, "utf-8")

    def test_inside_out_order_and_secrets_hidden(self):
        expected = ["a/b/deep.py", "a/mid.py", "root.py"]
        tools = ProjectTools(self.proj)
        self.assertEqual(tools.files(), expected)
        self.assertEqual(list(tools.read_all()["files"]), expected)
        self.assertEqual(tools.read_directory()["files"], expected)
        self.assertEqual([f["path"] for f in read_directory(self.proj)["files"]], expected)

    def test_default_stays_inside_root(self):
        with self.assertRaises(ToolError):
            ProjectTools(self.proj).read("../outside.txt")

    def test_read_anywhere(self):
        tools = ProjectTools(self.proj, read_anywhere=True)
        self.assertEqual(tools.read("../outside.txt"), "ngoai\n")
        self.assertEqual(tools.read(str(self.base / "outside.txt")), "ngoai\n")
        self.assertIn((self.base / "outside.txt").as_posix(), tools.read_all("..")["files"])

    def test_write_never_leaves_root(self):
        tools = ProjectTools(self.proj, read_anywhere=True)
        with self.assertRaises(ToolError):
            tools.write("../outside.txt", "hack")
        with self.assertRaises(ToolError):
            tools.remove_file("../outside.txt")
        self.assertEqual((self.base / "outside.txt").read_text("utf-8"), "ngoai\n")

    def test_secrets_blocked_even_when_reading_anywhere(self):
        tools = ProjectTools(self.proj, read_anywhere=True)
        for name in (".env", ".ssh/config", str(self.proj / ".env")):
            with self.assertRaises(ToolError):
                tools.read(name)

    @unittest.skipIf(os.name == "nt", "symlink needs privileges on Windows")
    def test_listing_does_not_follow_symlink_out(self):
        (self.proj / "link.txt").symlink_to(self.base / "outside.txt")
        tools = ProjectTools(self.proj)
        self.assertNotIn("link.txt", tools.files())


if __name__ == "__main__":
    unittest.main()
