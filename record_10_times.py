"""
this code is the same as record_single_voice but with a for loop if you dont want to run the code several times
"""

import pyaudio
import wave


frames_per_buffer = 3200
format = pyaudio.paInt16
channels = 1
rate = 16000
seconds = 2  # recording duration


p = pyaudio.PyAudio()

def record_audio(filename):
    stream = p.open(format=format,
                    channels=channels,
                    rate=rate,
                    input=True,
                    frames_per_buffer=frames_per_buffer)
    print(f"Recording {filename}...")
    frames = []
    for _ in range(int(rate / frames_per_buffer * seconds)):
        data = stream.read(frames_per_buffer)
        frames.append(data)
    stream.stop_stream()
    stream.close()

    wf = wave.open(filename, 'wb')
    wf.setnchannels(channels)
    wf.setsampwidth(p.get_sample_size(format))
    wf.setframerate(rate)
    wf.writeframes(b''.join(frames))
    wf.close()
    print(f"Saved {filename}\n")

name = input(f"name of the member : ")
for i in range(10):
    record_audio(f"off_{i+11}_{name}.wav")


p.terminate()
print("all recordings done")
