import unittest

from phedev.agent.brain import detect_intent


class IntentTests(unittest.TestCase):
    def test_file_requests_run_the_agent(self):
        for task in (
            ". Read project directory and identify real source files.",
            "đọc thư mục dự án",
            "đọc file trong thư mục con",
            "list all files",
        ):
            self.assertNotEqual(detect_intent(task), "chat", task)

    def test_small_talk_stays_chat(self):
        for task in ("xin chào", "bạn khỏe không", "hello"):
            self.assertEqual(detect_intent(task), "chat", task)


if __name__ == "__main__":
    unittest.main()
