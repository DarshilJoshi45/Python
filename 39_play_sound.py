# file: play_mp3_soundfile.py
import soundfile as sf
import sounddevice as sd
data,fs = sf.read("sound/test1.mp3")
sd.play(data,fs)
sd.wait()
