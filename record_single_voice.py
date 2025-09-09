import pyaudio
import wave

frames_per_buffer = 3200
format = pyaudio.paInt16
channels = 1
rate = 16000

p = pyaudio.PyAudio()

stream = p.open(
    format= format,
    channels= channels,
    rate= rate,
    input=True,
    frames_per_buffer= frames_per_buffer
)
print("start recording ....")

seconds = 2
frames = []
for i in range(0, int(rate/frames_per_buffer * seconds)):
    data = stream.read(frames_per_buffer)
    frames.append(data)

stream.stop_stream()
stream.close()
p.terminate()

obj = wave.open("off_[i]_(your name).wav", "wb")
obj.setnchannels(channels)
obj.setsampwidth(p.get_sample_size(format))
obj.setframerate(rate)
obj.writeframes(b"".join(frames))
obj.close()