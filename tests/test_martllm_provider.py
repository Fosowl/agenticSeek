import os
import sys
import unittest
from unittest.mock import MagicMock, patch

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import httpx
import openai

from sources.errors import AgenticSeekError, ProviderContext, ProviderError, diagnose_provider_error
from sources.llm_provider import Provider


class TestMartLLMProvider(unittest.TestCase):
    """Test cases for the MartLLM provider integration."""

    def test_unknown_provider_list_includes_martllm(self):
        with self.assertRaises(AgenticSeekError) as context:
            Provider("not-a-provider", "m")
        self.assertIn("martllm", str(context.exception.fixes))

    def test_get_api_key_reads_martllm_env(self):
        with patch.dict(os.environ, {"MARTLLM_API_KEY": "SI_SECRET_APIKEY_3F1XQMAQ"}):
            provider = Provider.__new__(Provider)
            self.assertEqual(provider.get_api_key("martllm"), "SI_SECRET_APIKEY_3F1XQMAQ")

    @patch('sources.llm_provider.OpenAI')
    @patch.dict(os.environ, {'MARTLLM_API_KEY': 'SI_SECRET_APIKEY_QF29VA5C'})
    def test_martllm_uses_base_url_key_and_model(self, mock_openai_class):
        mock_client = MagicMock()
        mock_openai_class.return_value = mock_client
        mock_response = MagicMock()
        mock_response.choices = [MagicMock(message=MagicMock(content="Hello!"))]
        mock_client.chat.completions.create.return_value = mock_response

        with patch.object(Provider, 'get_api_key', return_value='SI_SECRET_APIKEY_QF29VA5C'):
            provider = Provider("martllm", "deepseek/deepseek-v4.1-flash", is_local=False)
            history = [{"role": "user", "content": "Hello"}]
            result = provider.martllm_fn(history)

        self.assertEqual(result, "Hello!")
        mock_openai_class.assert_called_once_with(
            api_key="SI_SECRET_APIKEY_QF29VA5C",
            base_url="https://api.martllm.com/v1",
        )
        call_kwargs = mock_client.chat.completions.create.call_args[1]
        self.assertEqual(call_kwargs['model'], "deepseek/deepseek-v4.1-flash")

    @patch('sources.llm_provider.OpenAI')
    @patch.dict(os.environ, {'MARTLLM_API_KEY': 'SI_SECRET_APIKEY_QF29VA5C'})
    def test_martllm_local_not_supported(self, mock_openai_class):
        provider = Provider("martllm", "deepseek/deepseek-v4.1-flash", is_local=True)
        provider.api_key = 'SI_SECRET_APIKEY_QF29VA5C'
        with self.assertRaises(ProviderError) as context:
            provider.martllm_fn([{"role": "user", "content": "Hello"}])
        self.assertEqual(context.exception.kind, "local_unsupported")

    def test_missing_key_points_to_martllm_key_page(self):
        with patch.dict(os.environ, {"MARTLLM_API_KEY": ""}):
            with self.assertRaises(ProviderError) as context:
                Provider("martllm", "deepseek/deepseek-v4.1-flash")
        self.assertEqual(context.exception.kind, "missing_key")
        self.assertTrue(any("martllm.com" in fix for fix in context.exception.fixes))

    def test_auth_error_flags_non_ull_key(self):
        request = httpx.Request("POST", "https://api.martllm.com/v1/chat/completions")
        exc = openai.AuthenticationError(
            "Error code: 401 - Incorrect API key provided",
            response=httpx.Response(401, request=request),
            body={"message": "Incorrect API key provided"},
        )
        err = diagnose_provider_error(
            exc,
            ProviderContext("martllm", "deepseek/deepseek-v4.1-flash", api_key="not-a-martllm-key"),
        )
        self.assertEqual((err.kind, err.status_code), ("auth", 401))
        self.assertTrue(any("ull_" in cause for cause in err.causes))


if __name__ == '__main__':
    unittest.main()
