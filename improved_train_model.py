import pandas as pd
import os
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import classification_report, accuracy_score
import joblib

# Download NLTK data (only needed once)
try:
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except:
    nltk.download('stopwords')
    nltk.download('wordnet')
    nltk.download('omw-1.4')

# Get project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Dataset path
data_path = os.path.join(BASE_DIR, "data", "Symptom2Disease.csv")

# Load dataset
data = pd.read_csv(data_path)

# Text preprocessing function
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters and numbers
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    # Tokenize and remove stopwords
    tokens = [word for word in text.split() if word not in stop_words]
    # Lemmatize
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    # Join back to text
    return ' '.join(tokens)

# Preprocess all symptom texts
print("Preprocessing text data...")
data['processed_text'] = data['text'].apply(preprocess_text)

# Input and output
X = data["processed_text"]
y = data["label"]

# Enhanced TF-IDF Vectorizer with better parameters
vectorizer = TfidfVectorizer(
    max_features=1000,
    ngram_range=(1, 3),  # Use bigrams and trigrams
    min_df=1,
    max_df=0.9
)

X_vector = vectorizer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_vector, y, test_size=0.2, random_state=42, stratify=y
)

# Try different models to find the best one
models = {
    'KNN': KNeighborsClassifier(n_neighbors=3, weights='distance'),
    'SVM': SVC(kernel='linear', probability=True, random_state=42),
    'RandomForest': RandomForestClassifier(n_estimators=100, random_state=42),
    'NaiveBayes': MultinomialNB(alpha=0.1)
}

print("\nTraining and evaluating different models...")
best_model = None
best_score = 0
best_model_name = ""

for name, model in models.items():
    # Train model
    model.fit(X_train, y_train)
    
    # Evaluate with cross-validation
    cv_scores = cross_val_score(model, X_train, y_train, cv=5, scoring='accuracy')
    mean_score = cv_scores.mean()
    
    print(f"{name}: CV Accuracy = {mean_score:.4f}")
    
    if mean_score > best_score:
        best_score = mean_score
        best_model = model
        best_model_name = name

print(f"\nBest model: {best_model_name} with accuracy: {best_score:.4f}")

# Train the best model on all training data
best_model.fit(X_train, y_train)

# Final evaluation on test set
y_pred = best_model.predict(X_test)
test_accuracy = accuracy_score(y_test, y_pred)
print(f"Test set accuracy: {test_accuracy:.4f}")

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

# Save the best model and vectorizer
model_path = os.path.join(BASE_DIR, "models", "disease_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

joblib.dump(best_model, model_path)
joblib.dump(vectorizer, vectorizer_path)

print(f"\nModel trained successfully!")
print(f"Best model ({best_model_name}) saved in models folder")
print(f"Test accuracy: {test_accuracy:.4f}")

# Test with some sample predictions
print("\nTesting with sample symptoms:")
sample_symptoms = [
    "I have high fever severe headache and joint pain",
    "I have skin rash with itching and red spots",
    "I have cough and sore throat with fever",
    "I have joint pain and skin peeling"
]

for symptom in sample_symptoms:
    processed = preprocess_text(symptom)
    vector = vectorizer.transform([processed])
    prediction = best_model.predict(vector)[0]
    probability = best_model.predict_proba(vector)[0].max()
    print(f"Symptom: '{symptom}' -> Disease: {prediction} (Confidence: {probability:.2f})")
