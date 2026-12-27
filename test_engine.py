import unittest
from engine import Chatbot

class ChatbotTests(unittest.TestCase):
    def setUp(self):
        self.bot = Chatbot()

    def test_intents(self):
        for message, intent in [('Hi', 'greeting'), ('How do I register?', 'enrollment'),
                                ('course prices', 'fees'), ('office hours', 'hours'),
                                ('location', 'address'), ('thanks', 'thanks')]:
            with self.subTest(message=message):
                self.assertEqual(self.bot.reply(message)['intent'], intent)

    def test_followup(self):
        first = self.bot.reply('fees')
        second = self.bot.reply('tell me more', first['context'])
        self.assertEqual(second['intent'], 'fees')
        self.assertNotEqual(first['reply'], second['reply'])

    def test_unknown(self):
        self.assertEqual(self.bot.reply('purple elephant')['intent'], 'unknown')

if __name__ == '__main__':
    unittest.main()
