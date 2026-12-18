# 2. Model Picking: Choose the Right Model for Your Computer

Not every AI model fits on every computer. This section explains how to pick a model that runs well on your hardware, stays private, and supports your education goals.

## Model size, explained simply

Models are measured in parameters — the internal knobs the model adjusts while it learns. You will see sizes like 1B, 3B, 8B, 14B, and 70B. The "B" stands for billion. Generally, more parameters mean more capable answers, but also more memory, more disk space, and slower responses.

For learning and writing practice notes, you do not need the largest model. An 8B or 9B model is excellent for explaining terms, making study questions, and drafting note templates. A 70B model would be overkill for most laptops and would probably not run at all.

## Quantization, explained simply

You will see model names with tags like `llama3.1:8b-instruct-q4_K_M`. That last part is quantization — a way to shrink the model file so it uses less RAM while staying accurate.

- `q4_K_M` — 4-bit quantization. A good balance of size and quality. The default for most 8B models. Start here.
- `q8_0` — 8-bit quantization. A bigger file with slightly higher quality. Use this only if you have extra RAM and want the best answers.
- `q3_K_S` or `q2_K` — very small files for older computers. Answers may be noticeably simpler or less reliable.

Pick `q4_K_M` unless you have a specific reason not to.

## RAM rule of thumb

A rough estimate: allow about 1 GB of RAM per 1 billion parameters at 4-bit quantization, plus about 2 GB for your operating system and other apps. So an 8B model needs roughly 10 GB of RAM to run comfortably.

| Computer RAM | Suggested model size | Example models |
|--------------|----------------------|----------------|
| 8 GB | 1B–3B models | `llama3.2:1b`, `phi3.5:3.8b` |
| 16 GB | 7B–9B models | `llama3.1:8b`, `gemma2:9b` |
| 32 GB or more | 14B models | `llama3.1:14b` |

If your computer has 8 GB of RAM, do not start with an 8B model — the system will run out of memory. Start with a 1B or 3B model instead.

## Why smaller is often better for learning

Smaller models start faster, use less battery on a laptop, and are more than smart enough for education tasks like explaining medical terms, making flashcards, and practicing note templates. If your first model feels slow, try a smaller one before giving up.

## Models to try for healthcare education

These are general-purpose models suitable for studying, writing practice notes, and learning terminology. None of them are medical tools, and none should be used for clinical decisions:

- `llama3.1:8b` — strong all-rounder, good for explanations and practice scenarios
- `gemma2:9b` — compact, fast, clear writing
- `qwen2.5:7b` — handles reading and writing tasks well
- `phi3.5:3.8b` — small, good for older laptops
- `llama3.2:1b` — tiny, for very limited computers

Download one with:

```bash
ollama pull llama3.1:8b
```

## Trying more than one model

You can have several models on your computer at once. Download two or three, try each with the same education question, and keep the one whose answers you find clearest. Remove models you do not use to free disk space:

```bash
ollama rm phi3.5:3.8b
```

## Check that your model is fully local

After downloading, disconnect from the internet and run:

```bash
ollama run llama3.1:8b
```

If the model answers, it is running entirely on your computer. Nothing you type is uploaded, and no account or login is required.

## Reading model names

A model string like `llama3.1:8b-instruct-q4_K_M` tells you:
- `llama3.1` — the model family and version
- `8b` — 8 billion parameters
- `instruct` — tuned to follow instructions, good for chat
- `q4_K_M` — 4-bit quantization

## When a model feels too slow

Close your web browser and other apps, disconnect from the internet so background updates cannot run, and try again. If it is still slow, switch to a smaller model such as `phi3.5:3.8b` or `llama3.2:1b`.

## Next step

With a model downloaded and working offline, read [safe prompts](03-safe-prompts.md) to learn what to type — and what never to type — into your local AI.

---

**Asdale Dynamics, LLC — beginner-friendly AI education. Copyright (c) 2026 Asdale Dynamics, LLC.**
