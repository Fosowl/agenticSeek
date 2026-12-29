import json
import struct
import sys
import unittest
from unittest.mock import Mock, patch

import numpy as np

from sources import speech_to_text as stt


class TestFunASR(unittest.TestCase):
    def setUp(self):
        self.model = Mock()
        self.model.generate.return_value = [{"text": "<|en|><|NEUTRAL|>Goodbye."}]
        self.funasr = Mock()
        self.funasr.AutoModel.return_value = self.model
        self.vosk = Mock()
        self.vosk.Result.return_value = json.dumps({"text": "first pass"})
        self.vosk.FinalResult.return_value = self.vosk.Result.return_value
        self.vosk.PartialResult.return_value = json.dumps({"partial": "first"})
        self.vosk.AcceptWaveform.return_value = True
        patches = [
            patch.dict(sys.modules, funasr=self.funasr),
            patch.multiple(stt, create=True, IMPORT_FOUND=True, Model=Mock(),
                           KaldiRecognizer=Mock(return_value=self.vosk), SetLogLevel=Mock()),
            patch.object(stt, "_tts_start_callbacks", []),
            patch.object(stt, "_tts_stop_callbacks", []),
        ]
        for item in patches:
            item.start()
            self.addCleanup(item.stop)

    def test_default_does_not_load_funasr(self):
        mic = stt.Speech2Text(sample_rate=16000)
        self.assertEqual(mic.process_audio(b"\0\x20"), {"text": "first pass"})
        self.funasr.AutoModel.assert_not_called()

    def test_unknown_backend_is_actionable(self):
        with self.assertRaisesRegex(ValueError, "vosk.*funasr"):
            stt.Speech2Text(sample_rate=16000, backend="unknown")

    def test_missing_optional_dependency(self):
        with patch.dict(sys.modules, funasr=None):
            with self.assertRaisesRegex(RuntimeError, "pip install funasr"):
                stt.Speech2Text(sample_rate=16000, backend="funasr")

    def test_model_error_names_checkpoint(self):
        self.funasr.AutoModel.side_effect = OSError("offline")
        with self.assertRaisesRegex(RuntimeError, "iic/SenseVoiceSmall"):
            stt.Speech2Text(sample_rate=16000, backend="funasr")

    def test_second_pass_uses_complete_utterance_and_source_rate(self):
        self.vosk.AcceptWaveform.side_effect = [False, True, False]
        mic = stt.Speech2Text(sample_rate=48000, backend="funasr")
        self.assertIsNone(mic.process_audio(struct.pack("<h", -32768)))
        self.assertEqual(mic.get_partial(), {"partial": "first"})
        self.model.generate.assert_not_called()
        self.assertEqual(mic.process_audio(struct.pack("<h", 16384)), {"text": "Goodbye"})
        args = self.model.generate.call_args.kwargs
        self.assertEqual(args["fs"], 48000)
        self.assertEqual(args["input"].tolist(), [-1.0, 0.5])
        self.assertEqual(args["input"].dtype, np.float32)
        mic.process_audio(b"\0\x20")
        self.assertEqual(mic.get_final(), {"text": "Goodbye"})
        self.assertEqual(self.model.generate.call_args.kwargs["input"].tolist(), [0.25])
        self.funasr.AutoModel.assert_called_once()

    def test_mute_discards_audio_and_echo_stays_filtered(self):
        self.vosk.AcceptWaveform.side_effect = [False, True]
        self.model.generate.return_value = [{"text": "<|en|>Time to go!"}]
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        mic.process_audio(b"\x00\x40")
        stt.notify_tts_start()
        mic._audio_callback(b"\x00\x40", 1, None, None)
        stt.notify_tts_stop()
        mic._audio_callback(b"\0\x20", 1, None, None)
        self.assertIsNone(mic.get_result("time to go", timeout=0))
        self.assertEqual(self.model.generate.call_args.kwargs["input"].tolist(), [0.25])

    def test_too_long_skips_the_command_then_recovers(self):
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        discarded = mic.process_audio(bytes(31 * 16000 * 2))
        self.assertEqual(discarded, {})
        self.model.generate.assert_not_called()
        self.assertEqual(mic.process_audio(b"\0\x20"), {"text": "Goodbye"})

    def test_standalone_ok_is_an_existing_confirmation_phrase(self):
        self.model.generate.side_effect = [[{"text": "OK."}], [{"text": "Book a table."}]]
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        self.assertEqual(mic.process_audio(b"\0\x20"), {"text": "okay"})
        self.assertEqual(mic.process_audio(b"\0\x20"), {"text": "Book a table"})

    def test_empty_vosk_text_still_runs_sensevoice(self):
        self.vosk.Result.return_value = '{"text": ""}'
        self.model.generate.return_value = [{"text": "<|yue|>早晨。"}]
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        self.assertEqual(mic.process_audio(b"\0\x20"), {"text": "早晨"})

    def test_decode_failure_and_empty_output_never_forward_vosk_commands(self):
        self.vosk.Result.return_value = '{"text": "execute"}'
        self.model.generate.side_effect = [
            RuntimeError("failed"), [{"text": "<|nospeech|>"}], [{"text": "Try again!"}],
        ]
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        for expected in [None, None, {"text": "Try again"}]:
            mic._audio_callback(b"\0\x20", 1, None, None)
            self.assertEqual(mic.get_result(timeout=0), expected)

    def test_silence_and_reset_during_decoding_cannot_issue_commands(self):
        mic = stt.Speech2Text(sample_rate=16000, backend="funasr")
        self.assertEqual(mic.process_audio(bytes(32000)), {})
        self.model.generate.assert_not_called()

        def interrupt(**kwargs):
            mic.mute()
            mic.unmute()
            return [{"text": "execute"}]

        self.model.generate.side_effect = interrupt
        self.assertEqual(mic.process_audio(b"\0\x20"), {})
