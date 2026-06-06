"""Sanitized MiMo API probe preserved for future Voice Hub research.

This script is not part of the current English-Agent CLI. It requires a
MIMO_API_KEY environment variable and writes generated audio to mimo_outputs/.
"""

import base64
import json
import mimetypes
import os
from pathlib import Path

import requests


API_KEY = os.getenv("MIMO_API_KEY")
BASE_URL = os.getenv("MIMO_BASE_URL", "https://token-plan-sgp.xiaomimimo.com/v1")
CHAT_URL = f"{BASE_URL}/chat/completions"
OUTPUT_DIR = Path("mimo_outputs")

HEADERS = {
    "Content-Type": "application/json",
    "api-key": API_KEY or "",
}

TEXT_MODELS = ["mimo-v2.5-pro", "mimo-v2.5", "mimo-v2-pro"]
OMNI_MODELS = ["mimo-v2-omni"]
TTS_MODELS = [
    {"model": "mimo-v2.5-tts", "voice": "Chloe", "output": "mimo-v2.5-tts.wav"},
    {"model": "mimo-v2-tts", "voice": "mimo_default", "output": "mimo-v2-tts.wav"},
]


def call_mimo(payload: dict, timeout: int = 120) -> dict:
    response = requests.post(CHAT_URL, headers=HEADERS, json=payload, timeout=timeout)
    print("Status:", response.status_code)

    data = response.json()
    if response.status_code != 200:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        raise RuntimeError("Request failed")

    return data


def print_text_result(data: dict) -> None:
    message = data["choices"][0]["message"]
    print("Model:", data.get("model"))
    print("Answer:", message.get("content"))


def run_text_model(model: str) -> None:
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": "Reply in one short sentence. Say hello and name your model."}],
        "max_completion_tokens": 100,
        "stream": False,
    }
    print_text_result(call_mimo(payload))


def save_audio_from_response(data: dict, filename: str) -> None:
    audio = data["choices"][0]["message"].get("audio")
    if not audio or not audio.get("data"):
        raise RuntimeError("No audio data found in response")

    OUTPUT_DIR.mkdir(exist_ok=True)
    output_path = OUTPUT_DIR / filename
    output_path.write_bytes(base64.b64decode(audio["data"]))
    print(f"Saved audio: {output_path.resolve()}")


def run_tts_model(model: str, voice: str, output: str) -> None:
    payload = {
        "model": model,
        "messages": [
            {"role": "user", "content": "Speak in a calm, friendly English voice."},
            {"role": "assistant", "content": "Hello from MiMo text to speech. This is a short basic test."},
        ],
        "audio": {"format": "wav", "voice": voice},
        "stream": False,
    }
    save_audio_from_response(call_mimo(payload), output)


def build_voice_clone_audio_value(sample_path: Path) -> str:
    mime_type, _ = mimetypes.guess_type(sample_path.name)
    if sample_path.suffix.lower() == ".mp3":
        mime_type = "audio/mpeg"
    elif sample_path.suffix.lower() == ".wav":
        mime_type = "audio/wav"

    if mime_type not in {"audio/mpeg", "audio/mp3", "audio/wav"}:
        raise RuntimeError("Voice clone supports only .mp3 or .wav samples")

    return f"data:{mime_type};base64,{base64.b64encode(sample_path.read_bytes()).decode('utf-8')}"


def main() -> None:
    if not API_KEY:
        raise RuntimeError("Set MIMO_API_KEY before running this experiment.")

    print("Base URL:", BASE_URL)
    print("Output dir:", OUTPUT_DIR.resolve())

    for model in TEXT_MODELS:
        run_text_model(model)

    for item in TTS_MODELS:
        run_tts_model(item["model"], item["voice"], item["output"])


if __name__ == "__main__":
    main()
