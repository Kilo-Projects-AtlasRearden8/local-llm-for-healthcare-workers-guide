# STATUS

## What was built

A Markdown manual and static HTML site for nurses, nursing assistants, and aides who want to run large language models fully offline, for education only — never with patient data, never medical advice. Written in a warm, plain-English "friend would explain it" tone by Dylan Asdale, RN, of Asdale Dynamics, LLC.

Files:
- `idea.md` — idea record with VERDICT: BUILD
- `README.md` — project overview with copy-paste Usage commands; credits Dylan Asdale, RN, and Asdale Dynamics, LLC; mentions _The Massive AI Manual_ and dylanasdale.github.io
- `LICENSE` — MIT License, Copyright (c) 2026 Asdale Dynamics, LLC
- `manual/` — Markdown manual (4 docs): `index.md`, `01-ollama-setup.md`, `02-model-picking.md`, `03-safe-prompts.md` (~3175 words)
- `site/` — Static HTML site (5 files): `index.html`, `ollama-setup.html`, `model-picking.html`, `safe-prompts.html`, plus `style.css`
- `tests/test_site.py` — offline automated test suite (10 tests)
- `STATUS.md` — this file

## How to run it

Read the Markdown manual: open any file in `manual/` in a text editor.

Open the static site offline in any web browser:

```bash
open site/index.html        # macOS
start site/index.html       # Windows
xdg-open site/index.html    # Linux
```

Try the local AI (one-time internet for install, then fully offline):

```bash
curl -fsSL https://ollama.com/install.sh | sh   # Linux/Mac
ollama --version
ollama pull llama3.1:8b
# disconnect from the internet, then:
ollama run llama3.1:8b
```

Run the tests:

```bash
python3 -m pytest tests/
```

## Verification results

`python3 -m pytest tests/` — 10 passed, 0 failed (Python 3.13.5, pytest 9.1.1). Checks include: required files present, manual 3000+ words (3175), no filler or template content, all Markdown and HTML local links resolve, MIT copyright line exact, README Usage section with copy-paste commands, Dylan Asdale and Asdale Dynamics, LLC credited in README, privacy disclaimers present.

## Known gaps

- HTML pages are hand-written mirrors of the Markdown, not auto-generated; keep them in sync if the manual changes.
- No model file is included; the user downloads one (e.g. `ollama pull llama3.1:8b`) on their own machine.
- Content is education only and is not clinically validated; it is not medical advice.
- Verified with pytest only; no browser-based HTML rendering test is included.
- Ollama must be installed separately; it is not bundled with this guide.
