# Virtual Assistant

A Windows voice assistant that answers questions with a local Llama 3 model through [Ollama](https://ollama.com) and runs voice commands on your PC.

## What it does

| Say | Result |
|---|---|
| "open notepad" | Opens the app, or a website if no app matches |
| "wikipedia Alan Turing" | Reads a two-sentence summary |
| "play lofi music" | Plays the video on YouTube |
| "my name is Sam" / "what is my name" | Saves your name to a local file and recalls it |
| "shutdown" / "restart" | Shuts down or restarts the PC **immediately, without asking** |
| "stop" / "exit" | Ends the assistant |
| anything else | Answered by Llama 3 |

## How it works

1. `speech.py` records from the microphone and converts speech to text.
2. `main.py` matches the text against command keywords.
3. A matching command runs from `actions.py`. Everything else goes to the model in `brain.py`.
4. The reply is printed and spoken with `pyttsx3`.

The model runs on your machine. Speech recognition uses Google's web service, so it needs an internet connection and sends recorded audio to Google.

`brain.py` also has `classify_intent`, a prompt that sorts a command into one of eight categories. It is not connected to the main loop yet.

## Setup

You need Windows, a microphone, Python 3.9 and Ollama.

```
ollama pull llama3
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

To use another model, change `MODEL_NAME` in `config.py`.
