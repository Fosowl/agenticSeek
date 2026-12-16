import unittest
from unittest.mock import MagicMock, patch

from sources.llm_provider import Provider


class TestFluenceProvider(unittest.TestCase):
    @patch.object(Provider, "get_api_key", return_value="test-key")
    def test_request_goes_to_fluence(self, _key):
        provider = Provider("fluence", "openai/gpt-oss-120b")
        history = [{"role": "user", "content": "hi"}]
        with patch("sources.llm_provider.OpenAI") as client_cls:
            response = MagicMock()
            response.choices[0].message.content = "hello"
            client_cls.return_value.chat.completions.create.return_value = response
            self.assertEqual(provider.respond(history, verbose=False), "hello")
        client_cls.assert_called_once_with(api_key="test-key", base_url="https://api.fluence.cloud/v1")
        client_cls.return_value.chat.completions.create.assert_called_once_with(
            model="openai/gpt-oss-120b", messages=history
        )


if __name__ == "__main__":
    unittest.main()
