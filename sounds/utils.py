import librosa
import numpy as np

def process_audio(file_path):
    y, sr = librosa.load(file_path, duration=3)  # limit audio

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    feature = np.mean(mfcc.T, axis=0)

    intensity = float(np.mean(np.abs(y)))

    return feature, intensity