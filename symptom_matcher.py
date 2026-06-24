import re
import pandas as pd
from collections import defaultdict

class DiseasePredictor:
    def __init__(self):
        # Comprehensive disease symptom database
        self.disease_patterns = {
            'Dengue': {
                'primary_keywords': ['high fever', 'severe headache', 'pain behind eyes', 'joint pain', 'muscle pain'],
                'secondary_keywords': ['rash', 'red spots', 'vomiting', 'chills', 'back pain', 'body pain', 'bleeding'],
                'required_symptoms': ['fever'],
                'weight': 1.0
            },
            'Psoriasis': {
                'primary_keywords': ['skin rash', 'itching', 'scaly', 'peeling', 'silver scales'],
                'secondary_keywords': ['dry skin', 'red patches', 'joint pain', 'nails', 'pits', 'inflammation'],
                'required_symptoms': ['rash'],
                'weight': 1.0
            },
            'Common Cold': {
                'primary_keywords': ['sneezing', 'runny nose', 'cold', 'sore throat'],
                'secondary_keywords': ['chills', 'tired', 'weak', 'congestion', 'cough', 'headache'],
                'required_symptoms': ['runny nose', 'sneezing'],
                'weight': 1.0
            },
            'Bronchial Asthma': {
                'primary_keywords': ['breathing difficulty', 'wheezing', 'shortness of breath'],
                'secondary_keywords': ['cough', 'chest tightness', 'mucous', 'fatigue', 'fever'],
                'required_symptoms': ['breathing difficulty', 'wheezing'],
                'weight': 1.0
            },
            'Typhoid': {
                'primary_keywords': ['high fever', 'abdominal pain', 'constipation'],
                'secondary_keywords': ['diarrhea', 'chills', 'belly pain', 'weakness', 'headache'],
                'required_symptoms': ['fever'],
                'weight': 1.0
            },
            'diabetes': {
                'primary_keywords': ['frequent urination', 'thirst', 'dry mouth'],
                'secondary_keywords': ['blurred vision', 'fatigue', 'hunger', 'increased appetite'],
                'required_symptoms': ['frequent urination'],
                'weight': 1.0
            },
            'Fungal infection': {
                'primary_keywords': ['itching', 'rash', 'red', 'bumpy'],
                'secondary_keywords': ['discolored', 'nodular', 'raised lumps', 'inflamed'],
                'required_symptoms': ['rash', 'itching'],
                'weight': 1.0
            },
            'Chicken pox': {
                'primary_keywords': ['rash', 'blisters', 'itching', 'fever'],
                'secondary_keywords': ['red spots', 'bumps', 'vesicles'],
                'required_symptoms': ['rash', 'blisters'],
                'weight': 1.0
            },
            'Pneumonia': {
                'primary_keywords': ['cough', 'fever', 'chest pain'],
                'secondary_keywords': ['breathing difficulty', 'fatigue', 'phlegm', 'shortness of breath'],
                'required_symptoms': ['cough', 'fever'],
                'weight': 1.0
            },
            'Migraine': {
                'primary_keywords': ['severe headache', 'headache'],
                'secondary_keywords': ['nausea', 'vomiting', 'sensitivity', 'light', 'sound'],
                'required_symptoms': ['headache'],
                'weight': 1.0
            },
            'Arthritis': {
                'primary_keywords': ['joint pain', 'swelling', 'stiffness'],
                'secondary_keywords': ['inflammation', 'pain', 'limited movement'],
                'required_symptoms': ['joint pain'],
                'weight': 1.0
            },
            'Allergy': {
                'primary_keywords': ['itching', 'sneezing', 'rash', 'hives'],
                'secondary_keywords': ['swelling', 'congestion', 'watery eyes', 'allergic'],
                'required_symptoms': ['itching', 'sneezing'],
                'weight': 1.0
            },
            'Hypertension': {
                'primary_keywords': ['high blood pressure', 'headache'],
                'secondary_keywords': ['dizziness', 'chest pain', 'vision problems'],
                'required_symptoms': ['headache'],
                'weight': 1.0
            },
            'Jaundice': {
                'primary_keywords': ['yellow skin', 'yellow eyes', 'dark urine'],
                'secondary_keywords': ['itching', 'abdominal pain', 'fatigue'],
                'required_symptoms': ['yellow'],
                'weight': 1.0
            },
            'Malaria': {
                'primary_keywords': ['fever', 'chills', 'sweating'],
                'secondary_keywords': ['headache', 'body pain', 'fatigue', 'cyclic fever'],
                'required_symptoms': ['fever', 'chills'],
                'weight': 1.0
            },
            'Impetigo': {
                'primary_keywords': ['rash', 'blisters', 'sores'],
                'secondary_keywords': ['yellow crust', 'red skin', 'honey colored'],
                'required_symptoms': ['rash', 'sores'],
                'weight': 1.0
            },
            'Acne': {
                'primary_keywords': ['pimples', 'blackheads', 'whiteheads'],
                'secondary_keywords': ['oily skin', 'red spots', 'face'],
                'required_symptoms': ['pimples'],
                'weight': 1.0
            },
            'Varicose Veins': {
                'primary_keywords': ['swollen veins', 'leg pain'],
                'secondary_keywords': ['aching', 'blue veins', 'twisted veins'],
                'required_symptoms': ['veins'],
                'weight': 1.0
            },
            'Cervical spondylosis': {
                'primary_keywords': ['neck pain', 'stiffness'],
                'secondary_keywords': ['headache', 'shoulder pain', 'arm pain'],
                'required_symptoms': ['neck pain'],
                'weight': 1.0
            },
            'Dimorphic Hemorrhoids': {
                'primary_keywords': ['bleeding', 'pain', 'swelling'],
                'secondary_keywords': ['anus', 'rectal', 'bowel movement'],
                'required_symptoms': ['bleeding'],
                'weight': 1.0
            },
            'urinary tract infection': {
                'primary_keywords': ['frequent urination', 'burning', 'pain'],
                'secondary_keywords': ['urine', 'urgency', 'discomfort'],
                'required_symptoms': ['urination'],
                'weight': 1.0
            },
            'drug reaction': {
                'primary_keywords': ['rash', 'itching', 'swelling'],
                'secondary_keywords': ['fever', 'allergic', 'medication'],
                'required_symptoms': ['rash'],
                'weight': 1.0
            },
            'peptic ulcer disease': {
                'primary_keywords': ['stomach pain', 'burning'],
                'secondary_keywords': ['nausea', 'vomiting', 'bloating'],
                'required_symptoms': ['stomach pain'],
                'weight': 1.0
            },
            'gastroesophageal reflux disease': {
                'primary_keywords': ['heartburn', 'chest pain'],
                'secondary_keywords': ['acid', 'regurgitation', 'burping'],
                'required_symptoms': ['heartburn'],
                'weight': 1.0
            }
        }
    
    def preprocess_text(self, text):
        """Clean and normalize text for matching"""
        text = text.lower()
        # Remove special characters but keep spaces
        text = re.sub(r'[^a-zA-Z\s]', ' ', text)
        # Normalize multiple spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    
    def calculate_disease_score(self, symptoms_text, disease_name):
        """Calculate matching score for a specific disease"""
        if disease_name not in self.disease_patterns:
            return 0
        
        pattern = self.disease_patterns[disease_name]
        symptoms_lower = symptoms_text.lower()
        
        score = 0
        primary_matches = 0
        secondary_matches = 0
        required_matches = 0
        
        # Check primary keywords (higher weight)
        for keyword in pattern['primary_keywords']:
            if keyword in symptoms_lower:
                primary_matches += 1
                score += 3  # Primary keywords get 3 points
        
        # Check secondary keywords (lower weight)
        for keyword in pattern['secondary_keywords']:
            if keyword in symptoms_lower:
                secondary_matches += 1
                score += 1  # Secondary keywords get 1 point
        
        # Check required symptoms (must have at least one)
        for required in pattern['required_symptoms']:
            if required in symptoms_lower:
                required_matches += 1
        
        # Bonus for having required symptoms
        if required_matches > 0:
            score += 2
        
        # Normalize score
        max_possible = (len(pattern['primary_keywords']) * 3) + len(pattern['secondary_keywords']) + 2
        normalized_score = (score / max_possible) * 100 if max_possible > 0 else 0
        
        return normalized_score
    
    def predict_disease(self, symptoms_text):
        """Predict disease based on symptom matching"""
        symptoms_text = self.preprocess_text(symptoms_text)
        
        disease_scores = {}
        
        # Calculate score for each disease
        for disease_name in self.disease_patterns:
            score = self.calculate_disease_score(symptoms_text, disease_name)
            if score > 0:  # Only include diseases with some match
                disease_scores[disease_name] = score
        
        # Sort by score (descending)
        sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)
        
        if not sorted_diseases:
            return "Unknown", 0
        
        best_disease, best_score = sorted_diseases[0]
        
        # Only return prediction if confidence is reasonable
        if best_score < 20:
            return "Unknown", 0
        
        return best_disease, best_score
    
    def get_top_predictions(self, symptoms_text, top_k=3):
        """Get top k disease predictions"""
        symptoms_text = self.preprocess_text(symptoms_text)
        
        disease_scores = {}
        
        # Calculate score for each disease
        for disease_name in self.disease_patterns:
            score = self.calculate_disease_score(symptoms_text, disease_name)
            if score > 0:
                disease_scores[disease_name] = score
        
        # Sort by score (descending)
        sorted_diseases = sorted(disease_scores.items(), key=lambda x: x[1], reverse=True)
        
        return sorted_diseases[:top_k]

# Test the rule-based predictor
if __name__ == "__main__":
    predictor = DiseasePredictor()
    
    test_cases = [
        'I have high fever severe headache and joint pain',
        'I have skin rash with itching and red spots',
        'I have cough and sore throat with fever',
        'I have joint pain and skin peeling',
        'I have red itchy skin patches that are scaly',
        'I have breathing difficulty and wheezing',
        'I have high fever and chills with body pain',
        'I have frequent urination and thirst',
        'I have sneezing and runny nose',
        'I have itching and red bumpy rash'
    ]
    
    print("Testing Rule-Based Disease Predictor:")
    print("=" * 60)
    
    for i, symptoms in enumerate(test_cases, 1):
        disease, score = predictor.predict_disease(symptoms)
        print(f"{i}. Input: {symptoms[:50]}...")
        print(f"   Predicted: {disease} (Score: {score:.1f}%)")
        print()
