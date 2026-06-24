import pandas as pd
import os
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.svm import SVC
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

# Create disease-specific keyword mappings
disease_keywords = {
    'Dengue': ['high fever', 'severe headache', 'pain behind eyes', 'joint pain', 'muscle pain', 
               'body pain', 'rash', 'red spots', 'vomiting', 'chills', 'back pain', 'bleeding'],
    
    'Psoriasis': ['skin rash', 'itching', 'scaly', 'peeling', 'silver', 'scales', 'dry skin', 
                  'red patches', 'joint pain', 'nails', 'pits', 'inflammation'],
    
    'Common Cold': ['sneezing', 'runny nose', 'cold', 'chills', 'tired', 'weak', 'sore throat', 
                    'congestion', 'cough'],
    
    'Bronchial Asthma': ['breathing difficulty', 'wheezing', 'cough', 'shortness of breath', 
                         'chest tightness', 'mucous', 'fatigue', 'fever'],
    
    'Typhoid': ['high fever', 'abdominal pain', 'constipation', 'diarrhea', 'chills', 
                'belly pain', 'fever', 'weakness'],
    
    'diabetes': ['frequent urination', 'thirst', 'dry mouth', 'blurred vision', 'fatigue', 
                 'hunger', 'increased appetite'],
    
    'Fungal infection': ['itching', 'rash', 'red', 'bumpy', 'discolored', 'nodular', 
                         'raised lumps', 'inflamed'],
    
    'Chicken pox': ['rash', 'blisters', 'itching', 'fever', 'red spots', 'bumps'],
    
    'Pneumonia': ['cough', 'fever', 'chest pain', 'breathing difficulty', 'fatigue', 'phlegm'],
    
    'Migraine': ['severe headache', 'pain', 'nausea', 'vomiting', 'sensitivity', 'light'],
    
    'Arthritis': ['joint pain', 'swelling', 'stiffness', 'inflammation', 'pain'],
    
    'Allergy': ['itching', 'sneezing', 'rash', 'hives', 'swelling', 'congestion'],
    
    'Hypertension': ['high blood pressure', 'headache', 'dizziness', 'chest pain'],
    
    'Jaundice': ['yellow skin', 'yellow eyes', 'dark urine', 'itching', 'abdominal pain'],
    
    'Malaria': ['fever', 'chills', 'sweating', 'headache', 'body pain'],
    
    'Impetigo': ['rash', 'blisters', 'sores', 'yellow crust', 'red skin'],
    
    'Acne': ['pimples', 'blackheads', 'whiteheads', 'oily skin', 'red spots'],
    
    'Varicose Veins': ['swollen veins', 'leg pain', 'aching', 'blue veins'],
    
    'Cervical spondylosis': ['neck pain', 'stiffness', 'headache', 'shoulder pain'],
    
    'Dimorphic Hemorrhoids': ['bleeding', 'pain', 'swelling', 'anus'],
    
    'urinary tract infection': ['frequent urination', 'burning', 'pain', 'urine'],
    
    'drug reaction': ['rash', 'itching', 'swelling', 'fever', 'allergic'],
    
    'peptic ulcer disease': ['stomach pain', 'burning', 'nausea', 'vomiting'],
    
    'gastroesophageal reflux disease': ['heartburn', 'chest pain', 'acid', 'regurgitation']
}

# Enhanced text preprocessing
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    # Convert to lowercase
    text = text.lower()
    # Remove special characters but keep spaces
    text = re.sub(r'[^a-zA-Z\s]', ' ', text)
    # Tokenize and remove stopwords
    tokens = [word for word in text.split() if word not in stop_words and len(word) > 2]
    # Lemmatize
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    # Join back to text
    return ' '.join(tokens)

# Create enhanced training data with keyword matching
print("Creating enhanced training data...")
enhanced_data = []

for _, row in data.iterrows():
    original_text = row['text']
    disease = row['label']
    
    # Add original text
    enhanced_data.append({
        'text': original_text,
        'label': disease
    })
    
    # Add keyword-based variations
    if disease in disease_keywords:
        keywords = disease_keywords[disease]
        # Create combinations of keywords
        for i in range(0, len(keywords), 3):
            keyword_subset = keywords[i:i+3]
            if len(keyword_subset) >= 2:
                synthetic_text = f"I have {' and '.join(keyword_subset)}"
                enhanced_data.append({
                    'text': synthetic_text,
                    'label': disease
                })

# Convert to DataFrame
enhanced_df = pd.DataFrame(enhanced_data)

# Preprocess all texts
print("Preprocessing text data...")
enhanced_df['processed_text'] = enhanced_df['text'].apply(preprocess_text)

# Input and output
X = enhanced_df["processed_text"]
y = enhanced_df["label"]

print(f"Enhanced dataset size: {len(enhanced_df)} samples")
print(f"Disease distribution:")
print(enhanced_df['label'].value_counts())

# Enhanced TF-IDF Vectorizer
vectorizer = TfidfVectorizer(
    max_features=2000,
    ngram_range=(1, 3),
    min_df=1,
    max_df=0.95,
    sublinear_tf=True
)

X_vector = vectorizer.fit_transform(X)

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X_vector, y, test_size=0.2, random_state=42, stratify=y
)

# Train SVM with optimized parameters
model = SVC(
    kernel='linear',
    probability=True, 
    random_state=42,
    C=1.0,
    class_weight='balanced'
)

print("Training model...")
model.fit(X_train, y_train)

# Evaluate
y_pred = model.predict(X_test)
test_accuracy = accuracy_score(y_test, y_pred)
print(f"Test set accuracy: {test_accuracy:.4f}")

# Test with specific cases
test_cases = [
    ('I have high fever severe headache and joint pain', 'Dengue'),
    ('I have skin rash with itching and red spots', 'Chicken pox'),
    ('I have cough and sore throat with fever', 'Common Cold'),
    ('I have joint pain and skin peeling', 'Psoriasis'),
    ('I have red itchy skin patches that are scaly', 'Psoriasis'),
    ('I have breathing difficulty and wheezing', 'Bronchial Asthma'),
    ('I have high fever and chills with body pain', 'Typhoid'),
    ('I have frequent urination and thirst', 'diabetes'),
    ('I have sneezing and runny nose', 'Common Cold'),
    ('I have itching and red bumpy rash', 'Fungal infection')
]

print("\nTesting with specific symptoms:")
print("=" * 60)
correct = 0
for i, (symptoms, expected) in enumerate(test_cases, 1):
    processed = preprocess_text(symptoms)
    vector = vectorizer.transform([processed])
    prediction = model.predict(vector)[0]
    confidence = model.predict_proba(vector)[0].max()
    
    if prediction == expected:
        correct += 1
        status = '✅'
    else:
        status = '❌'
    
    print(f'{i}. {status} Input: {symptoms[:50]}...')
    print(f'   Expected: {expected}')
    print(f'   Predicted: {prediction} (Confidence: {confidence:.2f})')
    print()

print(f"Correct predictions: {correct}/{len(test_cases)} ({correct/len(test_cases)*100:.1f}%)")

# Save the improved model and vectorizer
model_path = os.path.join(BASE_DIR, "models", "disease_model.pkl")
vectorizer_path = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

joblib.dump(model, model_path)
joblib.dump(vectorizer, vectorizer_path)

print(f"\nImproved model saved successfully!")
print(f"Test accuracy: {test_accuracy:.4f}")
