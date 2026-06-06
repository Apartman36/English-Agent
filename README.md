# English-Agent

English-Agent is a local 10-minute-per-day English vocabulary trainer. It is built around personal word lists first: keep your own source `.txt` files, migrate them into a small JSON vocabulary database, and review a focused queue from the terminal.

The long-term direction is to connect this vocabulary memory to a personal Voice Hub with STT, TTS, pronunciation practice, and short daily speaking drills. The current repository is intentionally small and CLI-first.

## Current Features

- Import word pairs from plain text files in `english-agent/raw/`.
- Store vocabulary progress in local JSON under `english-agent/data/`.
- Run English-to-Russian, Russian-to-English, or mixed quiz sessions.
- Use exact-match validation first, then optional local LM Studio validation for semantic answers.
- Run in mock mode without LM Studio for smoke testing and basic CLI checks.
- Write session logs locally under `english-agent/logs/`.

## Project Structure

```text
english-agent/
  main.py                 CLI entry point
  config.py               Environment and path configuration
  requirements.txt        Minimal runtime dependencies
  .env.example            Local configuration template
  core/
    vocabulary.py         JSON vocabulary storage and review scheduling
    quiz.py               Quiz session flow
    llm_client.py         LM Studio-compatible validation client
    logger.py             Markdown session logging
  raw/
    Known_words[1].txt    Preserved personal source word list
    Learn_words.txt       Preserved personal source word list
    Words_to_Bot[1].txt   Preserved personal source word list
  scripts/
    migrate_txt.py        Convert raw text files into data/vocabulary.json
    smoke_test.py         Minimal local validation command
  utils/
    text.py               Text normalization and word-list parsing
docs/
  experiments/            Sanitized research/prototype scripts kept out of the CLI
```

## Setup

Use Python 3.10 or newer.

```powershell
cd C:\Users\hustlePC\PycharmProjects\English-Agent\english-agent
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
```

For a no-network local test, set this in `english-agent/.env`:

```env
LM_STUDIO_MOCK=true
```

## Import Words

The raw word lists are preserved in `english-agent/raw/`. Each non-comment line should look like:

```text
lake - озеро
permission - разрешение
```

Create or update the local vocabulary database:

```powershell
cd C:\Users\hustlePC\PycharmProjects\English-Agent\english-agent
python scripts\migrate_txt.py
```

This writes `english-agent/data/vocabulary.json`, which is ignored by git because it is local learning state.

## Run

```powershell
cd C:\Users\hustlePC\PycharmProjects\English-Agent\english-agent
python main.py
```

Useful English commands:

```text
start        Start a quiz session
next         Show the next word
status       Show vocabulary counts
add          Add word pairs manually
help         Show help
end          End the current session
exit         Exit
```

The CLI also contains Russian command aliases from the original prototype.

## Smoke Test

Run this after setup to verify imports, parsing, configuration, and mock-mode validation:

```powershell
cd C:\Users\hustlePC\PycharmProjects\English-Agent\english-agent
python scripts\smoke_test.py
```

## Optional LM Studio Validation

By default the app points at a local OpenAI-compatible LM Studio server:

```env
LM_STUDIO_API_BASE=http://localhost:1234/v1
LM_STUDIO_MODEL=qwen3.5-9b-instruct
LM_STUDIO_API_KEY=local-only
LM_STUDIO_MOCK=false
```

When LM Studio is running, the app can accept close synonyms or short descriptions instead of only exact string matches.

## Roadmap

- Daily 10-minute training loop with a clearer fixed session length.
- Personal word memory that tracks difficult directions and recurring mistakes.
- Voice Hub integration for spoken prompts and answers.
- STT input for pronunciation and recall practice.
- TTS examples for listening and shadowing.
- Import/export helpers for CSV and other personal learning sources.

## Notes

This is a personal learning tool, not a polished SaaS app. The repository is kept public-friendly by preserving source word lists, ignoring generated learning state, and keeping experimental API probes outside the CLI package.
