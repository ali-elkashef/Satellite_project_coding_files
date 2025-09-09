import sounddevice as sd
import joblib
from functions import extract_features_from_audio

# get the training model without re-training it again
model = joblib.load("voice_model.pkl")

def record_and_predict():
    duration = 2   # seconds
    sr = 16000     # sample rate

    print("say something...")
    audio = sd.rec(int(duration * sr), samplerate=sr, channels=1)
    sd.wait()

    audio = audio.flatten()
    features = extract_features_from_audio(audio, sr)

    prediction = model.predict([features])
    print("prediction:", prediction[0])

    return prediction[0]
