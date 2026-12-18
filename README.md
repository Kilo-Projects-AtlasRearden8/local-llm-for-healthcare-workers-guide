# Local LLM for Healthcare Workers — Education Only

A Markdown manual and static HTML site for nurses, nursing assistants, and aides who want to run large language models fully offline, for education only — never with patient data, never medical advice.

Written for healthcare staff who avoid AI today over privacy. Covers Ollama setup, model picking, and safe prompts. Created by Dylan Asdale, RN, of Asdale Dynamics, LLC.

## Usage

Read the Markdown manual:

```bash
ls manual/
```

Open the static site offline in your default web browser (no internet required after download):

```bash
# macOS
open site/index.html

# Windows
start site/index.html

# Linux
xdg-open site/index.html
```

Install Ollama (one-time setup, needs internet):

```bash
# Linux or Mac
curl -fsSL https://ollama.com/install.sh | sh

# Windows: download and run OllamaSetup.exe from https://ollama.com
```

Verify the install:

```bash
ollama --version
```

Pull a small education model (needs internet once):

```bash
ollama pull llama3.1:8b
```

Disconnect from the internet, then run the model fully offline:

```bash
ollama run llama3.1:8b
```

Type `/bye` to exit the chat.

Run the automated tests:

```bash
python3 -m pytest tests/
```

## How it's organized

- `manual/` — Markdown manual: `index.md`, `01-ollama-setup.md`, `02-model-picking.md`, `03-safe-prompts.md`
- `site/` — Static HTML site: `index.html`, `ollama-setup.html`, `model-picking.html`, `safe-prompts.html`, plus `style.css`
- `tests/` — Offline automated tests (pytest)
- `idea.md` — idea record with verdict
- `LICENSE` — MIT license

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Disclaimer

This guide is education only. It is not medical advice and never involves patient data. Asdale Dynamics, LLC makes no clinical claims.
