"""Optional CPU second pass for speech segmented by Vosk."""

import re
import sys

import numpy as np


class SenseVoice:
    def __init__(self, sample_rate: int):
        try:
            from funasr import AutoModel
        except ImportError as exc:
            raise RuntimeError("For stt_backend=funasr run: pip install funasr") from exc

        try:
            self.model = AutoModel(
                model="iic/SenseVoiceSmall", device="cpu",
                disable_update=True, disable_pbar=True,
            )
        except Exception as exc:
            raise RuntimeError(
                "Cannot load iic/SenseVoiceSmall. Check the model cache or allow "
                "the first download from ModelScope. Set stt_backend=vosk to opt out."
            ) from exc
        self.sample_rate = sample_rate
        self.reset()

    def reset(self):
        self._audio = bytearray()

    def feed(self, pcm: bytes):
        # Vosk may take arbitrarily long to detect a boundary. Do not retain
        # an unbounded recording or act on a truncated command.
        if self._audio is None:
            return
        if len(self._audio) + len(pcm) > 30 * self.sample_rate * 2:
            self._audio = None
        else:
            self._audio.extend(pcm)

    def finish(self) -> dict:
        audio = self._audio
        self.reset()
        pending = self._audio
        if audio is None:
            print("Voice input exceeded 30 seconds. Please repeat a shorter phrase.", file=sys.stderr)
            return {}
        if not audio or not any(audio):
            return {}

        try:
            samples = np.frombuffer(audio, dtype="<i2").astype(np.float32) / 32768.0
            rows = self.model.generate(
                input=samples, fs=self.sample_rate, language="auto", use_itn=True, cache={},
            )
            raw = rows[0]["text"] if rows else ""
            # Exit commands are matched exactly, without model tags or punctuation.
            text = re.sub(r"<\|[^|]*\|>", "", raw).strip().rstrip(".!?。！？").strip()
        except Exception as exc:
            print(f"SenseVoice failed ({type(exc).__name__}). Please repeat.", file=sys.stderr)
            return {}

        # SenseVoice can spell the CLI confirmation phrase "okay" as "OK".
        if text.lower() == "ok":
            text = "okay"

        # A reset or TTS mute during inference invalidates this turn.
        return {"text": text} if text and self._audio is pending else {}
