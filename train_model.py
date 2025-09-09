import os
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
from functions import extract_features

dataset_path = "D:\\new folder__v\\final-20250908T144557Z-1-001\\final\\dataset"
X, y = [], []

for label in os.listdir(dataset_path):
    folder = os.path.join(dataset_path, label)

    if not os.path.isdir(folder):
        continue  # just to make sure there's a folder

    for file in os.listdir(folder):
        if file.endswith(".wav"):
            filepath = os.path.join(folder, file)
            features = extract_features(filepath)

            X.append(features)
            y.append(label)

X = np.array(X)
y = np.array(y)

print("loaded samples: ",len(y))
print("classes:", set(y))

# train/test/split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
model = RandomForestClassifier(n_estimators=100)
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
print("acuracy:", accuracy_score(y_test, y_pred))

# Save model
joblib.dump(model, "voice_model.pkl")
print("Model saved as voice_model.pkl")