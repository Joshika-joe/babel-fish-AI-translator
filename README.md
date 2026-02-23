Babel Fish — AI Voice Translator

Babel Fish is an AI-powered multilingual voice translator that converts speech into text, translates it using a local Large Language Model (LLM), and speaks the translated result back to the user.

This project combines speech recognition, local LLM reasoning, translation, and speech synthesis into one seamless pipeline.

---

🚀 Features

- 🎤 Voice recording from microphone
- 🧠 Speech-to-Text using Whisper
- 🤖 Local LLM translation (Llama3 via Ollama)
- 🌍 Translate into any target language
- 🔊 Text-to-Speech output
- 💻 Clean Streamlit frontend (voice assistant style)
- ⚡ Runs locally (no paid API required)

---

🧠 System Architecture

🎤 Voice Input
↓
Whisper (Speech → Text)
↓
Llama3 (Local LLM Translation)
↓
Text-to-Speech (gTTS)
↓
🔊 Translated Voice Output


---

🛠️ Tech Stack

- Python
- OpenAI Whisper — Speech recognition
- Ollama + Llama3 — Local LLM
- gTTS — Text-to-Speech
- Streamlit — Frontend UI
- SoundDevice + SciPy — Audio recording

---

📂 Project Structure

BABEL_FISH/
│
├── auto_babel.py # Main voice pipeline
├── frontend.py # Streamlit UI
├── translator.py # LLM translation logic
├── tts.py # Text-to-speech
├── record.py # Audio recording
├── stt.py # Speech-to-text
├── requirements.txt # Dependencies
└── README.md


---

⚙️ Installation

1️⃣ Clone repository

```bash
git clone <your-repo-url>
cd BABEL_FISH

python -m venv .venv
.\.venv\Scripts\activate

pip install -r requirements.txt

winget install ffmpeg

ollama run llama3 #download ollama

streamlit run frontend.py
```

🌍 How It Works

-User clicks Record

-Audio is captured from microphone

-Whisper converts speech → text

-User selects target language

-Llama3 translates text

-gTTS generates translated speech

-Audio is played in the UI

💡 Example Use Cases

-Real-time language translation

-AI voice assistant prototype

-Multilingual communication tool

-Speech + LLM integration demo

🔥 Future Improvements

-Live conversation mode (Jarvis-style)

-Automatic language detection

-Real-time streaming translation

-Better TTS voices

-Deployment as web app

👨‍💻 Author

Joshika J

Built as an AI engineering project combining LLMs, speech processing, and frontend integration.
