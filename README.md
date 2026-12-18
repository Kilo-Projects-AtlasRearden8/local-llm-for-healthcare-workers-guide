# Local LLM for Healthcare Workers — Education Only

A plain-English, step-by-step guide for nurses, nursing assistants, and aides who want to try AI without sending patient data anywhere. Run a large language model fully offline on your own computer, for learning only — never medical advice, never with real patient information.

Written like a friend would explain it: no jargon unless it is explained, no condescension, no assumption that you already know how this works. Created by Dylan Asdale, RN, of Asdale Dynamics, LLC — the same voice behind _The Massive AI Manual_ and the hub site dylanasdale.github.io.

## Who this is for

You work in healthcare — long-term care, home health, hospice, a hospital, or a clinic — and you are curious about AI but have held back because you worry about privacy. Maybe you have heard that typing patient details into a cloud chatbot could violate HIPAA or put your job at risk. That is a smart worry.

This guide is for you if you want to:

- Study care conditions and medical terminology in plain English
- Practice writing shift notes and handover templates
- Build study questions and answer keys for your certifications
- Try AI without creating an account, handing over an email, or trusting a company with your data

You do not need a programming background, a credit card, or an account of any kind. If you can download a file and type into a terminal, you can use this guide.

## Usage

Read the Markdown manual in your favorite text editor:

```bash
ls manual/
```

Open the static HTML site in any web browser — it works fully offline after you download it:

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

## What is inside

- `manual/index.md` — welcome, who this is for, why offline matters, the two hard rules, FAQ
- `manual/01-ollama-setup.md` — install Ollama, download your first model, run it offline
- `manual/02-model-picking.md` — choose a model that fits your computer's memory
- `manual/03-safe-prompts.md` — safe education prompts, prompts to avoid, prompt basics
- `site/` — the same content as a static HTML site you can open in any browser
- `tests/` — offline automated tests you can run with pytest

## The two hard rules

1. **No patient data, ever.** Never type a real patient's name, date of birth, medical record number, room number, or any identifying detail into any AI tool — offline or online.
2. **No medical advice, ever.** This guide is education only. It does not diagnose, treat, or replace clinical judgment, facility policy, or your provider's instructions.

## About the author

Dylan Asdale is a registered nurse turned AI author and founder of Asdale Dynamics, LLC (Indiana, formed October 2026). He writes _The Massive AI Manual_ and runs the hub site dylanasdale.github.io, explaining AI "like a friend would": plain English, step by step, never condescending. Asdale Dynamics, LLC focuses on beginner-friendly AI education, books and guides, and practical tools.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC. See LICENSE.

## Disclaimer

This guide is education only. It is not medical advice and never involves patient data. Asdale Dynamics, LLC makes no clinical claims. Always check anything an AI writes against your textbook, your facility's policies, and your clinical instructor.
