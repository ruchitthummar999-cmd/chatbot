import unittest
from chatbot import normalize_input, get_bot_response, RESPONSES, EXIT_COMMANDS

class TestChatbot(unittest.TestCase):
    def test_normalize_input_basic(self):
        """Test normalization with simple lowercase inputs."""
        self.assertEqual(normalize_input("hello"), "hello")
        self.assertEqual(normalize_input("hi"), "hi")

    def test_normalize_input_casing(self):
        """Test normalization converts uppercase/mixed-case to lowercase."""
        self.assertEqual(normalize_input("HELLO"), "hello")
        self.assertEqual(normalize_input("Hi"), "hi")
        self.assertEqual(normalize_input("How Are You"), "how are you")

    def test_normalize_input_whitespace(self):
        """Test normalization strips extra spaces from start and end."""
        self.assertEqual(normalize_input("  hello  "), "hello")
        self.assertEqual(normalize_input("\twho is this\n"), "who is this")

    def test_normalize_input_punctuation(self):
        """Test normalization strips leading and trailing punctuation."""
        self.assertEqual(normalize_input("hello!"), "hello")
        self.assertEqual(normalize_input("how are you?"), "how are you")
        self.assertEqual(normalize_input("...your name..."), "your name")
        self.assertEqual(normalize_input("help."), "help")

    def test_normalize_input_empty(self):
        """Test normalization handles empty or None-like strings gracefully."""
        self.assertEqual(normalize_input(""), "")
        self.assertEqual(normalize_input("   "), "")

    def test_get_bot_response_known(self):
        """Test chatbot response for predefined inputs."""
        self.assertEqual(get_bot_response("hello"), RESPONSES["hello"])
        self.assertEqual(get_bot_response("hi"), RESPONSES["hi"])
        self.assertEqual(get_bot_response("how are you"), RESPONSES["how are you"])
        self.assertEqual(get_bot_response("your name"), RESPONSES["your name"])
        self.assertEqual(get_bot_response("help"), RESPONSES["help"])
        self.assertEqual(get_bot_response("bye"), RESPONSES["bye"])

    def test_get_bot_response_fuzzy(self):
        """Test chatbot response handles casing and punctuation appropriately."""
        self.assertEqual(get_bot_response("Hello!"), RESPONSES["hello"])
        self.assertEqual(get_bot_response("  How are you?  "), RESPONSES["how are you"])
        self.assertEqual(get_bot_response("your name."), RESPONSES["your name"])

    def test_get_bot_response_unknown(self):
        """Test chatbot fallback response for unrecognized queries."""
        fallback = "Sorry, I don't understand that."
        self.assertEqual(get_bot_response("who are you"), fallback)
        self.assertEqual(get_bot_response("random text"), fallback)
        self.assertEqual(get_bot_response(""), fallback)

    def test_exit_commands(self):
        """Test that configured exit commands match expected intents."""
        self.assertIn("bye", EXIT_COMMANDS)
        self.assertIn("exit", EXIT_COMMANDS)
        self.assertIn("quit", EXIT_COMMANDS)

if __name__ == "__main__":
    unittest.main()
