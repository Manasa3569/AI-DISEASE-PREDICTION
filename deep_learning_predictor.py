import numpy as np
import pandas as pd
import tensorflow as tf
from tensorflow import keras
from tensorflow.keras import layers
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

class DeepLearningPredictor:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.label_encoder = LabelEncoder()
        self.max_words = 10000
        self.max_len = 100
        self.embedding_dim = 100
        self.model = None
        self.tokenizer = None
        
        # Disease categories for multi-class classification
        self.diseases = [
            'Common Cold', 'Flu', 'COVID-19', 'Pneumonia', 'Bronchitis', 'Asthma',
            'Gastroenteritis', 'Food Poisoning', 'IBS', 'Ulcer', 'GERD',
            'Migraine', 'Headache', 'Epilepsy', 'Stroke', 'Parkinson',
            'Heart Attack', 'Hypertension', 'Arrhythmia', 'Angina',
            'Eczema', 'Psoriasis', 'Acne', 'Rosacea', 'Hives',
            'Hepatitis', 'Tuberculosis', 'Influenza',
            'Lupus', 'Rheumatoid Arthritis', 'Multiple Sclerosis', 'Type 1 Diabetes',
            'Depression', 'Anxiety', 'Bipolar Disorder', 'Schizophrenia'
        ]
        
    def preprocess_text(self, text):
        """Enhanced text preprocessing for deep learning"""
        text = text.lower()
        text = re.sub(r'[^a-zA-Z\s]', '', text)
        tokens = [w for w in text.split() if w not in self.stop_words]
        tokens = [self.lemmatizer.lemmatize(w) for w in tokens]
        return ' '.join(tokens)
    
    def create_training_data(self):
        """Create comprehensive training dataset for deep learning"""
        training_data = [
            # Respiratory
            ('fever cough sneezing sore throat runny nose headache fatigue mild symptoms', 'Common Cold'),
            ('high fever body aches headache fatigue cough chills severe symptoms', 'Flu'),
            ('fever cough shortness breath loss taste smell fatigue severe respiratory', 'COVID-19'),
            ('cough fever chest pain shortness breath fatigue severe pneumonia', 'Pneumonia'),
            ('cough mucus chest discomfort fatigue wheezing chronic bronchitis', 'Bronchitis'),
            ('wheezing shortness breath chest tightness cough asthma attack', 'Asthma'),
            
            # Digestive
            ('nausea vomiting diarrhea abdominal pain cramps gastroenteritis', 'Gastroenteritis'),
            ('nausea vomiting diarrhea abdominal pain fever food poisoning', 'Food Poisoning'),
            ('abdominal pain bloating diarrhea constipation cramps ibs', 'IBS'),
            ('stomach pain burning sensation nausea vomiting ulcer symptoms', 'Ulcer'),
            ('heartburn chest pain regurgitation difficulty swallowing gerd', 'GERD'),
            
            # Neurological
            ('severe headache nausea vomiting light sensitivity sound sensitivity migraine', 'Migraine'),
            ('head pain tension migraine sinus pressure headache', 'Headache'),
            ('seizures convulsions loss consciousness confusion epilepsy', 'Epilepsy'),
            ('facial drooping weakness speech difficulty vision problems stroke', 'Stroke'),
            ('tremor stiffness slow movement balance problems parkinson', 'Parkinson'),
            
            # Cardiovascular
            ('chest pain shortness breath sweating nausea dizziness heart attack', 'Heart Attack'),
            ('high blood pressure headache vision problems nosebleeds hypertension', 'Hypertension'),
            ('irregular heartbeat palpitations chest pain dizziness arrhythmia', 'Arrhythmia'),
            ('chest pain discomfort shortness breath fatigue angina', 'Angina'),
            
            # Dermatological
            ('dry itchy skin red patches inflammation eczema', 'Eczema'),
            ('red scaly patches itching burning skin psoriasis', 'Psoriasis'),
            ('pimples blackheads whiteheads oily skin acne', 'Acne'),
            ('facial redness flushing visible blood vessels rosacea', 'Rosacea'),
            ('itchy welts red skin swelling allergic reaction hives', 'Hives'),
            
            # Infectious
            ('jaundice fatigue abdominal pain nausea dark urine hepatitis', 'Hepatitis'),
            ('cough fever weight loss night sweats fatigue tuberculosis', 'Tuberculosis'),
            ('fever body aches headache fatigue cough influenza', 'Influenza'),
            
            # Autoimmune
            ('joint pain fatigue skin rash fever photosensitivity lupus', 'Lupus'),
            ('joint pain stiffness swelling fatigue rheumatoid arthritis', 'Rheumatoid Arthritis'),
            ('vision problems fatigue numbness weakness multiple sclerosis', 'Multiple Sclerosis'),
            ('increased thirst frequent urination weight loss fatigue diabetes', 'Type 1 Diabetes'),
            
            # Mental Health
            ('sadness hopelessness fatigue sleep changes appetite changes depression', 'Depression'),
            ('worry fear restlessness concentration problems physical symptoms anxiety', 'Anxiety'),
            ('mood swings energy changes sleep patterns activity levels bipolar', 'Bipolar Disorder'),
            ('hallucinations delusions disorganized thinking withdrawal schizophrenia', 'Schizophrenia')
        ]
        
        # Create variations for better training
        expanded_data = []
        for symptoms, disease in training_data:
            # Original
            expanded_data.append((symptoms, disease))
            
            # Add variations with different severity levels
            severity_levels = ['mild', 'moderate', 'severe']
            for severity in severity_levels:
                variant = f"{severity} {symptoms}"
                expanded_data.append((variant, disease))
            
            # Add variations with duration
            durations = ['acute', 'chronic', 'sudden']
            for duration in durations:
                variant = f"{duration} {symptoms}"
                expanded_data.append((variant, disease))
        
        return expanded_data
    
    def build_lstm_model(self, vocab_size, num_classes):
        """Build LSTM model for text classification"""
        model = keras.Sequential([
            layers.Embedding(vocab_size, self.embedding_dim, input_length=self.max_len),
            layers.LSTM(128, dropout=0.2, recurrent_dropout=0.2, return_sequences=True),
            layers.LSTM(64, dropout=0.2, recurrent_dropout=0.2),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(32, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def build_cnn_model(self, vocab_size, num_classes):
        """Build CNN model for text classification"""
        model = keras.Sequential([
            layers.Embedding(vocab_size, self.embedding_dim, input_length=self.max_len),
            layers.Conv1D(128, 5, activation='relu'),
            layers.GlobalMaxPooling1D(),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(32, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def build_bilstm_model(self, vocab_size, num_classes):
        """Build Bi-LSTM model for better context understanding"""
        model = keras.Sequential([
            layers.Embedding(vocab_size, self.embedding_dim, input_length=self.max_len),
            layers.Bidirectional(layers.LSTM(128, dropout=0.2, recurrent_dropout=0.2, return_sequences=True)),
            layers.Bidirectional(layers.LSTM(64, dropout=0.2, recurrent_dropout=0.2)),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(32, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def build_transformer_model(self, vocab_size, num_classes):
        """Build Transformer model for advanced text understanding"""
        # Simplified Transformer architecture
        model = keras.Sequential([
            layers.Embedding(vocab_size, self.embedding_dim, input_length=self.max_len),
            layers.MultiHeadAttention(num_heads=8, key_dim=self.embedding_dim),
            layers.LayerNormalization(),
            layers.GlobalAveragePooling1D(),
            layers.Dense(128, activation='relu'),
            layers.Dropout(0.3),
            layers.Dense(64, activation='relu'),
            layers.Dropout(0.2),
            layers.Dense(num_classes, activation='softmax')
        ])
        
        model.compile(
            optimizer='adam',
            loss='sparse_categorical_crossentropy',
            metrics=['accuracy']
        )
        
        return model
    
    def train_models(self):
        """Train multiple deep learning models"""
        print("Creating training data...")
        training_data = self.create_training_data()
        
        # Prepare data
        texts = [self.preprocess_text(item[0]) for item in training_data]
        labels = [item[1] for item in training_data]
        
        # Encode labels
        encoded_labels = self.label_encoder.fit_transform(labels)
        num_classes = len(self.label_encoder.classes_)
        
        # Tokenize text
        self.tokenizer = keras.preprocessing.text.Tokenizer(num_words=self.max_words)
        self.tokenizer.fit_on_texts(texts)
        
        sequences = self.tokenizer.texts_to_sequences(texts)
        X = keras.preprocessing.sequence.pad_sequences(sequences, maxlen=self.max_len)
        y = np.array(encoded_labels)
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)
        
        vocab_size = len(self.tokenizer.word_index) + 1
        
        # Build and train models
        self.models = {}
        
        models_config = {
            'lstm': self.build_lstm_model,
            'cnn': self.build_cnn_model,
            'bilstm': self.build_bilstm_model,
            'transformer': self.build_transformer_model
        }
        
        for model_name, model_builder in models_config.items():
            print(f"\nTraining {model_name.upper()} model...")
            
            model = model_builder(vocab_size, num_classes)
            
            # Train with early stopping
            early_stopping = keras.callbacks.EarlyStopping(
                monitor='val_loss', patience=10, restore_best_weights=True
            )
            
            history = model.fit(
                X_train, y_train,
                epochs=50,
                batch_size=16,
                validation_split=0.2,
                callbacks=[early_stopping],
                verbose=1
            )
            
            # Evaluate
            loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
            print(f"{model_name.upper()} Test Accuracy: {accuracy:.4f}")
            
            self.models[model_name] = model
        
        return self.models
    
    def predict_disease(self, symptoms_text, model_name='ensemble'):
        """Predict disease using deep learning models"""
        if not hasattr(self, 'models') or not self.models:
            print("Models not trained yet. Please train models first.")
            return None, 0.0
        
        # Preprocess input
        processed_text = self.preprocess_text(symptoms_text)
        
        # Tokenize and pad
        sequence = self.tokenizer.texts_to_sequences([processed_text])
        padded_sequence = keras.preprocessing.sequence.pad_sequences([sequence], maxlen=self.max_len)
        
        if model_name == 'ensemble':
            # Ensemble prediction
            predictions = {}
            for name, model in self.models.items():
                pred = model.predict(padded_sequence, verbose=0)[0]
                predicted_class = np.argmax(pred)
                confidence = pred[predicted_class] * 100
                disease = self.label_encoder.inverse_transform([predicted_class])[0]
                predictions[name] = {'disease': disease, 'confidence': confidence}
            
            # Weighted ensemble (simple average)
            disease_votes = {}
            total_confidence = 0
            
            for name, pred in predictions.items():
                disease = pred['disease']
                confidence = pred['confidence']
                
                if disease not in disease_votes:
                    disease_votes[disease] = 0
                disease_votes[disease] += confidence
                total_confidence += confidence
            
            # Get best prediction
            if disease_votes:
                best_disease = max(disease_votes, key=disease_votes.get)
                best_confidence = disease_votes[best_disease] / len(predictions)
            else:
                best_disease = "Unknown"
                best_confidence = 0.0
            
            return {
                'disease': best_disease,
                'confidence': best_confidence,
                'individual_predictions': predictions,
                'method': 'Deep Learning Ensemble'
            }
        
        else:
            # Single model prediction
            if model_name not in self.models:
                print(f"Model '{model_name}' not found. Available models: {list(self.models.keys())}")
                return None, 0.0
            
            model = self.models[model_name]
            prediction = model.predict(padded_sequence, verbose=0)[0]
            predicted_class = np.argmax(prediction)
            confidence = prediction[predicted_class] * 100
            disease = self.label_encoder.inverse_transform([predicted_class])[0]
            
            return {
                'disease': disease,
                'confidence': confidence,
                'method': f'Deep Learning ({model_name.upper()})'
            }
    
    def get_top_predictions(self, symptoms_text, top_k=3):
        """Get top K predictions with confidence scores"""
        if not hasattr(self, 'models') or not self.models:
            return []
        
        # Preprocess input
        processed_text = self.preprocess_text(symptoms_text)
        sequence = self.tokenizer.texts_to_sequences([processed_text])
        padded_sequence = keras.preprocessing.sequence.pad_sequences([sequence], maxlen=self.max_len)
        
        # Get predictions from all models
        all_predictions = {}
        
        for name, model in self.models.items():
            pred = model.predict(padded_sequence, verbose=0)[0]
            
            # Get top predictions for this model
            top_indices = np.argsort(pred)[-top_k:][::-1]
            
            for i, idx in enumerate(top_indices):
                disease = self.label_encoder.inverse_transform([idx])[0]
                confidence = pred[idx] * 100
                
                if disease not in all_predictions:
                    all_predictions[disease] = []
                all_predictions[disease].append(confidence)
        
        # Average confidence across models
        final_predictions = []
        for disease, confidences in all_predictions.items():
            avg_confidence = np.mean(confidences)
            final_predictions.append((disease, avg_confidence))
        
        # Sort by confidence
        final_predictions.sort(key=lambda x: x[1], reverse=True)
        
        return final_predictions[:top_k]
    
    def save_models(self, filepath_prefix):
        """Save all trained models and components"""
        # Save models
        for name, model in self.models.items():
            model.save(f"{filepath_prefix}_{name}.h5")
        
        # Save tokenizer and label encoder
        joblib.dump(self.tokenizer, f"{filepath_prefix}_tokenizer.pkl")
        joblib.dump(self.label_encoder, f"{filepath_prefix}_label_encoder.pkl")
        
        print(f"Models saved with prefix: {filepath_prefix}")
    
    def load_models(self, filepath_prefix):
        """Load trained models and components"""
        # Load tokenizer and label encoder
        self.tokenizer = joblib.load(f"{filepath_prefix}_tokenizer.pkl")
        self.label_encoder = joblib.load(f"{filepath_prefix}_label_encoder.pkl")
        
        # Load models
        self.models = {}
        model_names = ['lstm', 'cnn', 'bilstm', 'transformer']
        
        for name in model_names:
            try:
                self.models[name] = keras.models.load_model(f"{filepath_prefix}_{name}.h5")
                print(f"Loaded {name} model")
            except:
                print(f"Could not load {name} model")
        
        print(f"Models loaded with prefix: {filepath_prefix}")

# Usage example
if __name__ == "__main__":
    predictor = DeepLearningPredictor()
    
    # Train models
    models = predictor.train_models()
    
    # Test prediction
    test_symptoms = "severe headache with nausea and sensitivity to light"
    result = predictor.predict_disease(test_symptoms, model_name='ensemble')
    
    print(f"\nPrediction for: '{test_symptoms}'")
    print(f"Disease: {result['disease']}")
    print(f"Confidence: {result['confidence']:.2f}%")
    print(f"Method: {result['method']}")
    
    # Get top predictions
    top_predictions = predictor.get_top_predictions(test_symptoms, top_k=3)
    print(f"\nTop 3 predictions:")
    for disease, confidence in top_predictions:
        print(f"{disease}: {confidence:.2f}%")
    
    # Save models
    predictor.save_models('deep_learning_models')
