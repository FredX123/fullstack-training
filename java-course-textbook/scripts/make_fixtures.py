"""Create small original, deterministic fixtures; no downloaded audio or word lists."""
import math
from pathlib import Path
import struct
import wave

ROOT = Path(__file__).resolve().parents[1]
directory = ROOT / "fixtures"
directory.mkdir(exist_ok=True)
(directory / "words.txt").write_text("prism\n", encoding="utf-8")
(directory / "empty-words.txt").write_text("\n123\n", encoding="utf-8")
(directory / "not-audio.txt").write_text("This is a text file.\n", encoding="utf-8")
with wave.open(str(directory / "tone.wav"), "wb") as audio:
    audio.setparams((1, 2, 8000, 0, "NONE", "not compressed"))
    audio.writeframes(b"".join(struct.pack("<h", round(3000 * math.sin(2 * math.pi * 440 * i / 8000))) for i in range(2000)))
print("Created a 0.25-second original 440 Hz tone and word-list fixtures.")
