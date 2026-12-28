"""Gateway response handling and routing without network requests."""

import os
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from sources.errors import ProviderError
from sources.llm_provider import Provider


class TestGatewayResponses(unittest.TestCase):
    def setUp(self):
        self.history = [{"role": "user", "content": "hello"}]
        self.client = self.enter_patch(patch("sources.llm_provider.OpenAI"))
        self.enter_patch(patch("sources.llm_provider.load_dotenv"))
        self.enter_patch(
            patch.dict(
                os.environ,
                {
                    "OPENAI_API_KEY": "other-key",
                    "XINDU_API_KEY": "provider-key",
                },
            )
        )

    def enter_patch(self, patcher):
        self.addCleanup(patcher.stop)
        return patcher.start()

    def test_empty_chat_replies_use_the_existing_provider_error(self):
        create = self.client.return_value.chat.completions.create
        for name in ("openai", "openrouter", "trustedrouter", "google", "deepseek"):
            with patch.dict(os.environ, {f"{name.upper()}_API_KEY": "test-key"}):
                provider = Provider(name, "test-model")
                for content in (None, "", "   "):
                    with self.subTest(name=name, content=content):
                        choice = SimpleNamespace(
                            message=SimpleNamespace(content=content)
                        )
                        create.return_value = SimpleNamespace(choices=[choice])
                        with self.assertRaises(ProviderError) as error:
                            provider.respond(self.history, verbose=False)
                        self.assertEqual(error.exception.kind, "empty_response")

    def test_empty_choices_and_error_envelopes(self):
        provider = Provider("openai", "test-model")
        for response, kind in [
            (SimpleNamespace(choices=[]), "empty_response"),
            (SimpleNamespace(error={"message": "rejected other-key"}), "bad_response"),
        ]:
            with self.subTest(kind=kind):
                self.client.return_value.chat.completions.create.return_value = response
                with self.assertRaises(ProviderError) as error:
                    provider.respond(self.history, verbose=False)
                self.assertEqual(error.exception.kind, kind)
                self.assertNotIn("other-key", error.exception.summary())

    def test_xindu_uses_its_own_key_and_preserves_responses_input(self):
        self.history.insert(0, {"role": "system", "content": "be brief"})
        create = self.client.return_value.responses.create
        create.return_value = SimpleNamespace(error=None, output_text="    return 1\n")
        provider = Provider("xindu", "gpt-6.3-astra")
        self.assertEqual(
            provider.respond(self.history, verbose=False), "    return 1\n"
        )
        self.client.assert_called_once_with(
            api_key="provider-key", base_url="https://xindu.xyz/v1"
        )
        create.assert_called_once_with(
            model="gpt-6.3-astra", input=self.history, store=False
        )
        self.client.return_value.chat.completions.create.assert_not_called()

    def test_xindu_chat_models(self):
        create = self.client.return_value.chat.completions.create
        choice = SimpleNamespace(message=SimpleNamespace(content="done"))
        create.return_value = SimpleNamespace(choices=[choice])
        for model in ("claude-opus-5-6", "gemini-4-argon"):
            with self.subTest(model=model):
                self.assertEqual(
                    Provider("xindu", model).respond(self.history, verbose=False),
                    "done",
                )
                create.assert_called_with(model=model, messages=self.history)
        self.client.return_value.responses.create.assert_not_called()

    def test_missing_key_and_local_mode_never_construct_a_cloud_client(self):
        with (
            patch.dict(os.environ, {"XINDU_API_KEY": "  "}),
            self.assertRaises(ProviderError) as missing,
        ):
            Provider("xindu", "gpt-6.3-astra")
        self.assertEqual(missing.exception.kind, "missing_key")
        self.assertIn("XINDU_API_KEY", missing.exception.summary())
        with self.assertRaises(ProviderError) as local:
            Provider("xindu", "gpt-6.3-astra", is_local=True).respond(self.history)
        self.assertEqual(local.exception.kind, "local_unsupported")
        self.client.assert_not_called()


if __name__ == "__main__":
    unittest.main()
