import unittest
from unittest.mock import patch, MagicMock
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sources.llm_provider import Provider
from sources.errors import KEY_PAGES, KEY_PREFIXES, PROVIDER_LABELS, ProviderError

MODEL = "deepseek-v4-1-flash-1214"
HISTORY = [{"role": "user", "content": "Hello"}]


class TestFlatkeyProvider(unittest.TestCase):
    """Test cases for Flatkey provider integration."""

    @patch('sources.llm_provider.OpenAI')
    @patch.dict(os.environ, {'FLATKEY_API_KEY': 'sk-test'})
    def test_flatkey_sends_key_model_and_history(self, mock_openai_class):
        """flatkey_fn must call Flatkey with the key from .env and the configured model."""
        mock_client = mock_openai_class.return_value
        mock_client.chat.completions.create.return_value = MagicMock(
            choices=[MagicMock(message=MagicMock(content="Hello!"))])

        provider = Provider("flatkey", MODEL, is_local=False)
        self.assertEqual(provider.flatkey_fn(HISTORY), "Hello!")

        mock_openai_class.assert_called_once_with(api_key="sk-test", base_url="https://router.flatkey.ai/v1")
        mock_client.chat.completions.create.assert_called_once_with(model=MODEL, messages=HISTORY)

    @patch('sources.llm_provider.OpenAI')
    def test_flatkey_local_not_supported(self, mock_openai_class):
        """Flatkey is a cloud API, so is_local=True must be refused before any request."""
        provider = Provider("flatkey", MODEL, is_local=True)
        with self.assertRaises(ProviderError) as context:
            provider.flatkey_fn(HISTORY)
        self.assertEqual(context.exception.kind, "local_unsupported")
        mock_openai_class.assert_not_called()

    @patch('sources.llm_provider.load_dotenv')
    @patch.dict(os.environ, {}, clear=True)
    def test_flatkey_missing_key_names_where_to_get_one(self, _load_dotenv):
        """Without a key the error must name the variable and the page that creates keys."""
        with self.assertRaises(ProviderError) as context:
            Provider("flatkey", MODEL, is_local=False)
        self.assertEqual(context.exception.kind, "missing_key")
        self.assertIn(KEY_PAGES["flatkey"], " ".join(context.exception.fixes))

    def test_flatkey_is_known_to_the_error_messages(self):
        self.assertEqual(PROVIDER_LABELS["flatkey"], "Flatkey")
        self.assertEqual(KEY_PREFIXES["flatkey"], "sk-")


if __name__ == '__main__':
    unittest.main()
