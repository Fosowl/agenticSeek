import sys
import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

from sources.errors import ProviderError
from sources.llm_provider import Provider


class TestAnthropicProvider(unittest.TestCase):
    def setUp(self):
        with patch.object(Provider, "get_api_key", return_value="test-key"):
            self.provider = Provider("anthropic", "claude-sonnet-4")

    def respond(self, content):
        sdk = MagicMock()
        sdk.Anthropic.return_value.messages.create.return_value = SimpleNamespace(content=content)
        with patch.dict(sys.modules, {"anthropic": sdk}):
            return self.provider.respond([{"role": "user", "content": "Hello"}], verbose=False)

    def test_preserves_all_text_in_order(self):
        content = [
            SimpleNamespace(type="text", text="First\n"),
            SimpleNamespace(type="tool_use"),
            SimpleNamespace(type="text", text="Second"),
        ]
        self.assertEqual(self.respond(content), "First\nSecond")

    def test_skips_leading_non_text(self):
        content = [SimpleNamespace(type="thinking"), SimpleNamespace(type="text", text="Hello")]
        self.assertEqual(self.respond(content), "Hello")

    def test_no_text_raises_empty_response(self):
        for content in ([], [SimpleNamespace(type="thinking")]):
            with self.subTest(content=content), self.assertRaises(ProviderError) as error:
                self.respond(content)
            self.assertEqual(error.exception.kind, "empty_response")
