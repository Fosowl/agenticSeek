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

    def respond(self, content, stop_reason="end_turn"):
        sdk = MagicMock()
        self.create = sdk.Anthropic.return_value.messages.create
        self.create.return_value = SimpleNamespace(content=content, stop_reason=stop_reason)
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

    def test_leaves_room_for_long_replies(self):
        """Regression: replies were cut at 1,024 tokens, too short for a script or a plan."""
        self.respond([SimpleNamespace(type="text", text="Hello")])
        self.assertGreaterEqual(self.create.call_args.kwargs["max_tokens"], 8192)

    def test_cut_off_reply_is_returned_with_a_warning(self):
        content = [SimpleNamespace(type="text", text="First half")]
        with patch("sources.llm_provider.pretty_print") as shown:
            self.assertEqual(self.respond(content, stop_reason="max_tokens"), "First half")
        self.assertIn("cut off", shown.call_args.args[0])

    def test_complete_reply_has_no_warning(self):
        with patch("sources.llm_provider.pretty_print") as shown:
            self.respond([SimpleNamespace(type="text", text="Hello")])
        shown.assert_not_called()

    def test_reply_cut_off_before_any_text_names_the_limit(self):
        with self.assertRaises(ProviderError) as error:
            self.respond([SimpleNamespace(type="thinking")], stop_reason="max_tokens")
        self.assertEqual(error.exception.kind, "empty_response")
        self.assertIn("output limit", error.exception.message)
