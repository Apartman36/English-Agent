# English-Agent CLI

This folder contains the current runnable vocabulary trainer. See the repository-level `README.md` for the full project overview, setup, roadmap, and public portfolio notes.

Quick local check:

```powershell
python scripts\smoke_test.py
```

Typical flow:

```powershell
pip install -r requirements.txt
copy .env.example .env
python scripts\migrate_txt.py
python main.py
```
