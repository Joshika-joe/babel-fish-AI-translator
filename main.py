import whisper
from translator import translate
from tts import speak

# Load model
model = whisper.load_model("base")

# STT
result = model.transcribe("audio.wav")
text = result["text"]

print("You said:", text)

# Translation
translated = translate(text)
print("Translated:", translated)

# Speak
speak(translated)