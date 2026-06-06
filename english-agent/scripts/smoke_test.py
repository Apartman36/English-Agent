"""Small validation command for the local English-Agent CLI project."""

import os
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

from config import Config
from core.llm_client import LLMClient
from core.vocabulary import VocabularyManager
from utils.text import parse_word_line


def main() -> None:
    os.environ["LM_STUDIO_MOCK"] = "true"

    parsed = parse_word_line("lake - озеро")
    assert parsed == ("lake", "озеро")

    config = Config.load(PROJECT_ROOT)
    assert config.mock_mode is True

    vocab = VocabularyManager(config.vocab_file)
    assert isinstance(vocab.get_total_count(), int)

    client = LLMClient(
        api_base=config.api_base,
        model=config.model,
        api_key=config.api_key,
        mock_mode=True,
    )
    response = client.validate_translation(
        word_en="lake",
        word_ru="озеро",
        user_answer="lake",
        direction="ru_to_en",
    )
    assert response.accepted is True

    print("Smoke test passed.")


if __name__ == "__main__":
    main()
