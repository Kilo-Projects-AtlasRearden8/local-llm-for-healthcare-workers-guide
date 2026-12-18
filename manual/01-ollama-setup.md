# 1. Ollama Setup: Run a Local LLM Offline

This section walks you through installing Ollama, downloading your first model, and running it with no internet connection. Ollama is a free, open-source application that downloads and runs large language models on your own computer. Once a model is downloaded, it lives on your machine and never needs the internet again.

## Who this section is for

You do not need to be a programmer. If you can download a file and copy text into a terminal, you can do this. Every step includes commands you can copy and paste.

## How Ollama keeps your data private

Ollama downloads model files to your computer and runs them there. When you type a chat message, the model processes it on your own processor and memory. Nothing you type is uploaded to Ollama's servers, to any cloud provider, or to the model's creators. After you disconnect from the internet, Ollama keeps working exactly the same way. That is what makes it suitable for education in healthcare, where patient details must never leave your device.

## What you need before you start

- A computer running Windows 10 or 11, macOS, or Linux.
- At least 8 GB of RAM. 16 GB is more comfortable. 32 GB or more lets you run larger, more capable models.
- About 10–15 GB of free disk space for your first model. Models are large files; a typical 8B model is roughly 4–5 GB.
- Admin rights to install software. If you use a work device, ask your IT department first.

## Check your RAM

Before you pick a model later, it helps to know how much memory your computer has:

- Windows: open Task Manager, go to Performance, and look at Memory.
- Mac: click the Apple menu, choose About This Mac or System Settings, and look for Memory.
- Linux: open a terminal and run `free -h`.

Write the number down. You will match it to a model in section 2.

## Step 1: Download and install Ollama

1. Go to https://ollama.com from any device with internet.
2. Click the download button for your operating system.
   - Windows: downloads `OllamaSetup.exe`
   - Mac: downloads `Ollama-darwin.zip`
   - Linux: the site gives you a one-line terminal command
3. Run the installer and follow the prompts. On Windows and Mac, Ollama adds an icon to your menu bar or system tray so you can see whether it is running.

Linux users can paste this into a terminal:

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

After installation, open a terminal (Command Prompt or PowerShell on Windows, Terminal on Mac, any terminal on Linux) and type:

```bash
ollama --version
```

You should see something like `ollama version 0.5.x`. If the terminal says the command is not found, restart your terminal and try again. If it still does not work, reinstall Ollama.

## Step 2: Start Ollama

Ollama runs as a background service. On Windows and Mac it usually starts automatically after installation and shows an icon in the tray or menu bar. On Linux, start it with:

```bash
ollama serve
```

Leave that terminal window open while you use Ollama, or open a second terminal for the commands below. You only need to start the service once per computer restart.

## Step 3: Download your first model

With internet still on, download a small, capable education model:

```bash
ollama pull llama3.1:8b
```

This downloads a file of roughly 4.7 GB to your computer. Watch the progress bar. The download only needs internet this one time. When it finishes, the model is stored locally and will work with the internet turned off.

To see every model you have downloaded, run:

```bash
ollama list
```

You will see the model name, size, and when you last used it.

## Step 4: Turn the internet off and try it

Disconnect your computer from Wi-Fi (or unplug the ethernet cable). Run the model:

```bash
ollama run llama3.1:8b
```

You will see a prompt like `>>>`. Type something educational and unrelated to patients, for example:

```
Explain the difference between hypotension and hypertension in plain English, as if I were a new nursing assistant.
```

The model will answer using only the files on your computer. No data is sent to any server. Type `/bye` to exit the chat and return to your terminal.

## Try a few more starter conversations

These are safe, education-only ideas to try with your new local model:

- "List five early signs of dementia in plain language."
- "What does NPO mean in a hospital, and why does it matter?"
- "Help me practice a shift handover. Give me a blank template with sections for patient status, medications, and follow-up tasks. Do not include patient names."
- "Write three study questions about infection control, with an answer key."

## Where models are stored

Ollama keeps downloaded models in a hidden folder on your machine:
- Windows: `C:\Users\<yourname>\.ollama\models`
- Mac and Linux: `~/.ollama/models`

You can back up or delete that folder like any other files. Deleting it removes all downloaded models and frees the disk space.

## Keeping Ollama up to date

When a new version of Ollama is available, download the installer again from ollama.com and run it. Your downloaded models stay in place. To update a specific model to a newer release, run `ollama pull <modelname>` again with the internet on.

## Uninstalling Ollama

If you ever want to remove Ollama completely:
- Windows: uninstall it from Settings > Apps, then delete the `.ollama` folder in your user profile.
- Mac: drag Ollama from Applications to the Trash, then delete `~/.ollama`.
- Linux: remove the ollama package you installed, then delete `~/.ollama`.

## Troubleshooting

| Problem | What to try |
|---------|-------------|
| `ollama: command not found` | Restart your terminal, or reinstall Ollama |
| Pull fails with a network error | Check your internet connection; the download only needs internet once |
| Model is slow or won't start | Free up RAM by closing other apps; try a smaller model (see section 2) |
| Chat answers seem cut off | Type `/bye` and run `ollama run` again |
| Ollama icon missing from menu bar | Restart Ollama from your applications folder |

Once you finish this section, move on to [model picking](02-model-picking.md) to choose the right model for your computer.

---

**Asdale Dynamics, LLC — beginner-friendly AI education. Copyright (c) 2026 Asdale Dynamics, LLC.**
