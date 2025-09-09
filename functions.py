import librosa
import numpy as np

def extract_features(filepath, n_mfcc=13):
    """Extract MFCC features from a wav file."""
    audio, sr = librosa.load(filepath, sr=None)
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
    mfcc_scaled = np.mean(mfcc.T, axis=0)
    return mfcc_scaled

def extract_features_from_audio(audio, sr, n_mfcc=13):
    """Extract MFCC from raw audio (live recording)."""
    mfcc = librosa.feature.mfcc(y=audio, sr=sr, n_mfcc=n_mfcc)
    mfcc_scaled = np.mean(mfcc.T, axis=0)
    return mfcc_scaled
