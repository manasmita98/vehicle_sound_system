import librosa
import numpy as np
import os
import pickle
from sklearn.model_selection import train_test_split
from sklearn.svm import SVC

DATASET_PATH = "dataset"


def extract_features(file_path):
    y, sr = librosa.load(file_path, duration=3)

    mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=13)
    mfcc_scaled = np.mean(mfcc.T, axis=0)

    return mfcc_scaled


X = []
y = []

# Load dataset
for label in os.listdir(DATASET_PATH):
    folder = os.path.join(DATASET_PATH, label)

    for file in os.listdir(folder):
        file_path = os.path.join(folder, file)

        try:
            features = extract_features(file_path)
            X.append(features)
            y.append(label)
        except:
            print("Error in file:", file_path)

X = np.array(X)
y = np.array(y)

print("Total samples:", len(X))

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = SVC(kernel='linear')
model.fit(X_train, y_train)

# Accuracy
accuracy = model.score(X_test, y_test)
print("Accuracy:", accuracy)

# Save model
os.makedirs("ml_model", exist_ok=True)

with open("ml_model/model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model saved successfully")