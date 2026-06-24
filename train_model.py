import pandas as pd
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
import joblib

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
data_path = os.path.join(BASE_DIR, "data", "Symptom2Disease.csv")

# Load dataset
data = pd.read_csv(data_path)

# Input and output
X = data["text"]
y = data["label"]

# Convert text → numbers
vectorizer = TfidfVectorizer()
X_vector = vectorizer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_vector, y, test_size=0.2, random_state=42
)

# Train model
model = KNeighborsClassifier()
model.fit(X_train, y_train)

# Save model
model_path = os.path.join(BASE_DIR, "models", "disease_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

joblib.dump(model, model_path)
joblib.dump(vectorizer, vectorizer_path)

print("Model trained successfully!")
print("Model saved in models folder")