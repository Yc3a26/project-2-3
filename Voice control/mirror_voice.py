import math
import re
import socket
from collections import deque
from pathlib import Path

import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

PEOPLE = ("Cecilia", "Lyra", "Boyd", "Hanyi", "Jiaming", "Yuting", "Winnie", "Molly", "Sam")
THRESHOLD = 0.008
MODEL_RATE = 16000


def osc_string(value):
    data = value.encode("ascii") + b"\0"
    return data + b"\0" * (-len(data) % 4)


def listen(stream, block_size):
    pre_roll = deque(maxlen=4)
    blocks_waiting = 0
    peak_level = 0.0
    while True:
        block, _ = stream.read(block_size)
        samples = block[:, 0].copy()
        pre_roll.append(samples)
        level = float(np.sqrt(np.mean(samples ** 2)))
        if level >= THRESHOLD:
            break
        peak_level = max(peak_level, level)
        blocks_waiting += 1
        if blocks_waiting == 50:
            print(
                f"Waiting for speech. Mic level: {peak_level:.4f} "
                f"(recording starts at {THRESHOLD:.4f}).",
                flush=True,
            )
            blocks_waiting = 0
            peak_level = 0.0

    recording = list(pre_roll)
    quiet_blocks = 0
    for _ in range(100):
        block, _ = stream.read(block_size)
        samples = block[:, 0].copy()
        recording.append(samples)
        if np.sqrt(np.mean(samples ** 2)) < THRESHOLD:
            quiet_blocks += 1
            if quiet_blocks >= 8:
                break
        else:
            quiet_blocks = 0
    return np.concatenate(recording)


def main():
    print("Loading Whisper. First launch downloads the model.", flush=True)
    model = WhisperModel(
        "base.en", device="cpu", compute_type="int8",
        download_root=str(Path(__file__).with_name("models")),
    )
    input_device = sd.default.device[0]
    input_info = sd.query_devices(input_device, kind="input")
    rate = int(input_info["default_samplerate"])
    print(f"Microphone: {input_info['name']}", flush=True)
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sender:
        while True:
            print(f'Listening. Say "I am" followed by a name: {", ".join(PEOPLE)}.', flush=True)
            with sd.InputStream(device=input_device, samplerate=rate, channels=1, dtype="float32") as stream:
                audio = listen(stream, round(rate / 10))
            if rate != MODEL_RATE:
                positions = np.arange(math.ceil(len(audio) * MODEL_RATE / rate))
                audio = np.interp(
                    positions * rate / MODEL_RATE, np.arange(len(audio)), audio
                ).astype(np.float32)
            segments, _ = model.transcribe(
                audio,
                language="en",
                beam_size=3,
                hotwords=", ".join(PEOPLE),
                vad_filter=True,
                vad_parameters={"min_silence_duration_ms": 300},
                condition_on_previous_text=False,
            )
            transcript = " ".join(segment.text.strip() for segment in segments)
            if not any(character.isalpha() for character in transcript):
                print("Audio recorded, but Whisper returned no words.", flush=True)
                continue
            print("Heard:", transcript, flush=True)
            matches = [
                name for name in PEOPLE
                if re.search(r"\b" + re.escape(name) + r"\b", transcript, re.IGNORECASE)
            ]
            if len(matches) == 1:
                packet = b"".join(map(osc_string, ("/mirror/person", ",s", matches[0])))
                sender.sendto(packet, ("127.0.0.1", 9000))
                print("Sent:", matches[0], flush=True)
            else:
                print("No unique name matched. Please try again.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        pass
