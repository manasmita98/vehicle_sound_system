import pickle
import numpy as np
import os

# Load model only once (IMPORTANT for performance)
model_path = os.path.join(os.path.dirname(__file__), 'model.pkl')

with open(model_path, 'rb') as f:
    model = pickle.load(f)


def predict_sound(feature):
    feature = np.array(feature).reshape(1, -1)
    prediction = model.predict(feature)
    return prediction[0]