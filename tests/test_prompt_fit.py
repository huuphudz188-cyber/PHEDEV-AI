import unittest

from phedev.agent.brain import is_identity_question
from phedev.engine.llama import EngineError, LlamaEngine


class FitTests(unittest.TestCase):
    def setUp(self):
        self.engine = LlamaEngine.__new__(LlamaEngine)
        self.engine.context = 8192
        self.engine.count_tokens = lambda text: len(text) // 3  # bộ đếm giả

    def cost(self, messages):
        return sum(len(m["content"]) // 3 + 8 for m in messages)

    def test_huge_system_prompt_is_shortened(self):
        system = "DAU " + "x" * 60000 + " ACTION-FORMAT"
        out = self.engine.fit_messages(
            [{"role": "system", "content": system}, {"role": "user", "content": "nhiệm vụ"}], 1024)
        self.assertLessEqual(self.cost(out), 8192 - 1024 - 32)
        self.assertTrue(out[0]["content"].startswith("DAU "))
        self.assertTrue(out[0]["content"].endswith("ACTION-FORMAT"))
        self.assertEqual(out[1]["content"], "nhiệm vụ")

    def test_user_text_is_never_cut(self):
        with self.assertRaises(EngineError):
            self.engine.fit_messages([{"role": "user", "content": "y" * 60000}], 1024)

    def test_identity(self):
        for text in ("bạn là ai tạo", "bạn là ai", "ai tạo ra bạn", "who are you"):
            self.assertTrue(is_identity_question(text), text)
        self.assertFalse(is_identity_question("tạo class User"))


if __name__ == "__main__":
    unittest.main()
