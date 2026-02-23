import whisper

model = whisper.load_model("base")
result = model.transcribe("audio.wav")

print("You said:", result["text"])
