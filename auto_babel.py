import sounddevice as sd
from scipy.io.wavfile import write

def record_audio(filename="audio.wav", seconds=5):

    fs = 44100

    print("🎤 Speak now...")

    audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
    sd.wait()

    write(filename, fs, audio)

    print("Recording finished.")

import whisper

model = whisper.load_model("base")

def speech_to_text(filename="audio.wav"):

    result = model.transcribe(filename)

    text = result["text"]

    print("🧠 You said:", text)

    return text

from translator import translate
from tts import speak
if __name__ == "__main__":

    # 1️⃣ Record voice
    record_audio()

    # 2️⃣ Convert speech to text
    text = speech_to_text()

    # 3️⃣ Ask user target language
    language = input("Enter target language: ")

# 4️⃣ Translate
    translated = translate(text, language)

    print("🌍 Translated:", translated)

# 5️⃣ Speak result
    speak(translated, language)