import streamlit as st
from auto_babel import record_audio, speech_to_text
from translator import translate
from tts import speak

# ---------- PAGE ----------
st.set_page_config(
    page_title="Babel Fish Voice Assistant",
    page_icon="🎤",
    layout="centered"
)

st.title("🎤 Babel Fish Voice Assistant")
st.caption("Speak naturally • Translate instantly")

st.markdown("---")

# ---------- LANGUAGE INPUT ----------
language = st.text_input(
    "Target Language",
    placeholder="Example: Tamil, French, Japanese..."
)

st.markdown("")

# ---------- STATUS PLACEHOLDER ----------
status = st.empty()

# ---------- MIC BUTTON ----------
if st.button("🎤 Start Listening", use_container_width=True):

    if not language:
        st.warning("Please enter target language.")
        st.stop()

   
    status.info("🎤 Listening...")

    record_audio()

    status.info("🧠 Understanding speech...")
    text = speech_to_text()

    st.success("✔ Speech captured")
    st.write("**You said:**")
    st.info(text)

    status.info("🌍 Translating...")
    translated = translate(text, language)

    st.write("**Translated:**")
    st.success(translated)

    status.info("🔊 Speaking...")
    speak(translated, language)

    status.success("✨ Done")

    st.audio("output.mp3")

st.markdown("---")
st.caption("Powered by Whisper + Llama3 + Streamlit")