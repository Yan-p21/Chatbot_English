# FRIDAY – English Tutor Chatbot

FRIDAY is a console chatbot that helps you practise English.

### Side learning goal
Learning Python and the basics of chatbots and LLMs.

> Work in progress: this README describes the current state and will grow with the project.

## Features

The app has a menu with three modes:

| Mode | What it does | Needs an OpenAI key? |
|---|---|---|
| **1 – Chat conversation** | A written conversation with FRIDAY, an AI tutor that adapts to your level and briefly corrects your mistakes. | Yes |
| **2 – Voice conversation** | Talk to FRIDAY with your microphone, and she answers aloud with a natural voice (Ava). You can still type if you prefer. | Yes |
| **3 – Vocabulary** | Shows an English word for your level with an example sentence. You type the French translation and earn points. | No |

- FRIDAY **remembers previous conversations**. They are saved locally, and only the last 20 messages are sent to the API to keep costs low.
- If the API is unavailable, FRIDAY shows a clear message (for example "No internet connection") and you go back to the menu instead of the app crashing.
- In voice mode, press **Enter on an empty line** to start recording, speak, then press **Enter** again to stop. Your speech is transcribed by OpenAI and sent to FRIDAY.
- Your profile (name, level, score, learned words) is saved locally and reloaded on the next start.

## Requirements

- **Windows** and a **microphone** (for mode 2). Some dependencies only exist on Windows.
- An **internet connection** for modes 1 and 2: FRIDAY's answers and the speech-to-text come from the OpenAI API. Only mode 3 (vocabulary) works offline.
- **Python 3.12**
- An **OpenAI API key** with credit, for modes 1 and 2. The project uses `gpt-6-luna`, OpenAI's cheapest model.

## Installation

```powershell
git clone https://github.com/Yan-p21/Chatbot_English.git
cd Chatbot_English
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Then create a file named `.env` in the project folder with your own key:

```
OPENAI_API_KEY=sk-...
```

The `.env` file is ignored by Git. Never commit your key.

## Usage

```powershell
python main.py
```

On the first start, the app asks for your name, age and English level (A1 to C2). Then choose a mode from the menu:

```
What do you want to practice?
  - 1 : Chat Conversation with FRIDAY
  - 2 : Voice conversation with FRIDAY
  - 3 : Practice Vocabulary
  - q or quit : Quit the program
```

Type `q` or `quit` inside a mode to go back to the menu.

**Costs:** mode 3 (vocabulary) is free. Modes 1 and 2 use your OpenAI credit, but with `gpt-6-luna` a typical conversation costs less than one cent. FRIDAY's voice is free: she speaks with the Microsoft voice "Ava" through [edge-tts](https://github.com/rany2/edge-tts) (unofficial library, needs internet) and falls back to the built-in Windows voice "Microsoft Zira" if this service is unavailable. Speech-to-text (`gpt-transcribe`) costs about $0.0045 per minute of recording.

## Project structure

```
main.py             Entry point: profile, main menu
tutor.py            Conversation with FRIDAY (OpenAI API, history, error handling)
voice.py            Text-to-speech: Ava (edge-tts, online), Windows voice as fallback (pyttsx3)
microphone.py       Record from the microphone and transcribe speech to text
history_storage.py  Save / load the conversation history
user.py             Create the user profile
storage.py          Save / load the user profile
word.py             Choose vocabulary words by level
word_storage.py     Load / save the vocabulary list
exercise.py         Translation exercise
data/vocabulary.json  Vocabulary list (A1 and B1 words)
```

The files `data/user.json`, `data/history.json`, `data/recording.wav` and `data/speech.mp3` are created automatically on your computer and are not part of the repository.

## Roadmap

- Long-term memory: remember your interests and frequent mistakes
- Role plays (restaurant, job interview, ...)
- More vocabulary and more flexible answers in the vocabulary mode
- Graphical user interface (web frontend)
