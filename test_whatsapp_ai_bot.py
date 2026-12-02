import unittest
from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parent))
import whatsapp_ai_bot as m
class T(unittest.TestCase):
    def test_session_grows(self):
        inbox = m.Inbox()
        inbox.on_message("+15551212", "Hello")
        second = inbox.on_message("+15551212", "Again")
        self.assertIn("2 in this chat", second["reply"])
    def test_bad_phone(self):
        with self.assertRaises(ValueError):
            m.Inbox().on_message("1555", "Hi")
    def test_empty_audio(self):
        with self.assertRaises(ValueError):
            m.Inbox().on_message("+15551212", " ", "audio")
