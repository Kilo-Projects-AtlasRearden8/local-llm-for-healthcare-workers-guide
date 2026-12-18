# Local AI for Healthcare Workers: Education Only

Welcome. This guide is for nurses, certified nursing assistants (CNAs), home health aides, and healthcare students who are curious about artificial intelligence but nervous about privacy. It shows you how to run a large language model (LLM) entirely offline on your own computer, so nothing you type ever leaves your machine. You do not need a programming background, a credit card, or an account of any kind. If you can download a file and type into a terminal, you can use this guide.

## Who this is for

You work in healthcare — long-term care, home health, hospice, a hospital, or a clinic — and you want to use AI for learning and preparation: studying care conditions, practicing how to write shift notes, or learning medical terminology in plain English. You may have avoided AI tools so far because you are worried about patient privacy, HIPAA, or losing your job if something you type ends up on someone else's server. That is a smart worry, and this guide takes it seriously. Nothing here requires you to share anything about real patients, and nothing here asks you to trust a cloud service with sensitive information.

## Why offline matters

Cloud AI tools are convenient, but they work by sending what you type to a server owned by someone else. You cannot see where that data goes, who can read it, or whether it is used to train future versions of the model. In healthcare, that is a real problem. Even a detail that seems harmless — a room number, a shift time, a medication name — can be enough to identify a real person when combined with other information. Once it leaves your device, you cannot take it back.

Running a model offline with Ollama changes that equation. The model lives on your computer. When you type a question, your own processor and memory do the work. Nothing is uploaded. There is no account to create, no email to hand over, and no privacy policy to hope you are reading correctly. After the one-time download, you can turn off your Wi-Fi and the model keeps working exactly the same way. That is the privacy guarantee this guide is built around.

## The two hard rules

1. **No patient data, ever.** Never type a real patient's name, date of birth, medical record number, room number, or any detail that could identify a person into any AI tool, offline or online.
2. **No medical advice, ever.** This guide is education only. It does not diagnose, treat, or replace clinical judgment, facility policy, or your provider's instructions.

## What is inside

1. [Ollama setup](01-ollama-setup.md) — install Ollama, download a model, and run it with the internet turned off.
2. [Model picking](02-model-picking.md) — choose a model that fits your computer and your learning goals.
3. [Safe prompts](03-safe-prompts.md) — example prompts for education, plus prompts to avoid.

## How to use this guide

Read it in order if you are new to local AI, or jump straight to the section you need. Every step includes copy-and-paste commands. Take it one step at a time, and stop whenever you want — the guide will be here when you come back. There is no rush, and there are no stupid questions. The same content is also available as a static HTML site in the `site/` folder — open `site/index.html` in any web browser, no internet required.

## Frequently asked questions

**Can I use this at work?**
Yes, for personal education and study on your own device or with your facility's permission. Never use it with real patient records unless your employer has approved the specific tool and workflow.

**Do I need an account or a credit card?**
No. Ollama and the models in this guide are free. There is no sign-up, no subscription, and no credit card required.

**Will this work on an old computer?**
Yes. Choose a small model such as `llama3.2:1b` or `phi3.5:3.8b` (see section 2). Older laptops can run small models acceptably; larger models need more RAM.

**Is my data really private with Ollama?**
Yes, once a model is downloaded it runs entirely on your computer. Disconnect from the internet and the model still works, which proves nothing is being sent anywhere.

**What if my IT department blocks the Ollama download?**
Ask your IT department about installing software on a work device. You can also use this guide on a personal computer at home for your own study.

**Does this replace my nursing textbooks or facility training?**
No. This guide is a study aid only. Always check AI output against your textbook, your facility's policies, and your clinical instructor.

**Can I share this guide with coworkers?**
Yes. It is open source under the MIT license. Emphasize the two hard rules when you share it: no patient data, and no medical advice.

## A safe way to practice

Pick one quiet evening and try this routine on your own computer:

1. Install Ollama and download `llama3.1:8b` (section 1).
2. Turn off Wi-Fi.
3. Run `ollama run llama3.1:8b` and type one safe prompt from section 3.
4. Read the answer, then check it against your textbook or facility policy.
5. Type `/bye` to end the chat.

If the answer sounds wrong or makes a clinical claim, discard it and ask your instructor. Treat every session as a study session, never as a source of patient instructions.

---

**Asdale Dynamics, LLC — beginner-friendly AI education. Copyright (c) 2026 Asdale Dynamics, LLC.**
