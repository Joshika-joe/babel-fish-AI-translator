import sounddevice as sd
from scipy.io.wavfile import write

fs = 44100   # sample rate
seconds = 5  # recording duration

print("Recording... Speak now!")

audio = sd.rec(int(seconds * fs), samplerate=fs, channels=1)
sd.wait()  # wait until recording finished

write("audio.wav", fs, audio)

print("Recording saved as audio.wav")