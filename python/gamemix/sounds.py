from __future__ import annotations

import math
import struct
import wave
from io import BytesIO

import pygame


def _tone_wav(freq: float, ms: int, volume: float = 0.35) -> bytes:
    rate = 22050
    n = int(rate * ms / 1000)
    buf = BytesIO()
    with wave.open(buf, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(rate)
        frames = bytearray()
        for i in range(n):
            t = i / rate
            sample = volume * math.sin(2 * math.pi * freq * t)
            if i < 200:
                sample *= i / 200
            if i > n - 200:
                sample *= (n - i) / 200
            frames += struct.pack("<h", int(sample * 32767))
        w.writeframes(frames)
    return buf.getvalue()


class SoundBank:
    def __init__(self) -> None:
        self.enabled = True
        self._ok = None
        self._bad = None
        self._win = None
        pygame.mixer.init(frequency=22050, size=-16, channels=1, buffer=512)
        try:
            self._ok = pygame.mixer.Sound(buffer=_tone_wav(660, 120))
            self._bad = pygame.mixer.Sound(buffer=_tone_wav(220, 180))
            self._win = pygame.mixer.Sound(buffer=_tone_wav(880, 280))
        except pygame.error:
            self._ok = self._bad = self._win = None

    def success(self) -> None:
        if self.enabled and self._ok:
            self._ok.play()

    def error(self) -> None:
        if self.enabled and self._bad:
            self._bad.play()

    def win(self) -> None:
        if self.enabled and self._win:
            self._win.play()
