from gtts import gTTS

# language mapping
LANG_CODES = {
    "hindi": "hi",
    "kannada": "kn",
    "tamil": "ta",
    "english": "en",
    "french": "fr",
    "spanish": "es",
    "japanese": "ja",
    "german": "de",
    "arabic": "ar"
}

def speak(text, language):

    lang_code = LANG_CODES.get(language.lower(), "en")

    tts = gTTS(text=text, lang=lang_code)
    tts.save("output.mp3")

    print("🔊 Audio generated.")