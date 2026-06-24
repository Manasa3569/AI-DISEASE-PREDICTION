import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Any
import joblib
from collections import defaultdict
import json

# Import all our models
from symptom_matcher import DiseasePredictor
from disease_info import DiseaseInfo
from enhanced_symptom_analyzer import EnhancedSymptomAnalyzer
from deep_learning_predictor import DeepLearningPredictor
from medical_knowledge_graph import MedicalKnowledgeGraph

class IntegratedPredictionSystem:
    def __init__(self):
        """Initialize the integrated prediction system with all models"""
        
        # Initialize all components
        self.rule_predictor = DiseasePredictor()
        self.disease_info = DiseaseInfo()
        self.enhanced_analyzer = EnhancedSymptomAnalyzer()
        self.deep_learning_predictor = DeepLearningPredictor()
        self.knowledge_graph = MedicalKnowledgeGraph()
        
        # Model weights for ensemble
        self.model_weights = {
            'rule_based': 0.20,      # Rule-based system
            'enhanced_ml': 0.30,     # Enhanced ML ensemble
            'deep_learning': 0.35,   # Deep learning ensemble
            'knowledge_graph': 0.15   # Knowledge graph
        }
        
        # Confidence thresholds
        self.confidence_thresholds = {
            'high': 80,
            'medium': 60,
            'low': 40
        }
        
        # Initialize trained models flag
        self.models_trained = False
    
    def train_all_models(self):
        """Train all machine learning models"""
        print("Training Enhanced ML models...")
        self.enhanced_analyzer.train_models()
        
        print("Training Deep Learning models...")
        self.deep_learning_predictor.train_models()
        
        self.models_trained = True
        print("All models trained successfully!")
    
    def predict_disease_comprehensive(self, symptoms_text: str) -> Dict[str, Any]:
        """Make comprehensive prediction using all models"""
        
        # Preprocess symptoms
        symptoms_list = self._extract_symptoms(symptoms_text)
        
        # Get predictions from all models
        predictions = {}
        
        # 1. Rule-based prediction
        rule_pred, rule_score = self.rule_predictor.predict_disease(symptoms_text)
        predictions['rule_based'] = {
            'disease': rule_pred,
            'confidence': rule_score,
            'method': 'Rule-Based Analysis'
        }
        
        # 2. Enhanced ML ensemble prediction
        if self.models_trained:
            enhanced_result = self.enhanced_analyzer.predict_disease_ensemble(symptoms_text)
            if enhanced_result:
                predictions['enhanced_ml'] = {
                    'disease': enhanced_result['disease'],
                    'confidence': enhanced_result['confidence'],
                    'method': 'Enhanced ML Ensemble',
                    'category': enhanced_result.get('category', 'Unknown'),
                    'individual_predictions': enhanced_result.get('individual_predictions', {})
                }
        
        # 3. Deep learning prediction
        if self.models_trained:
            dl_result = self.deep_learning_predictor.predict_disease(symptoms_text, model_name='ensemble')
            if dl_result:
                predictions['deep_learning'] = {
                    'disease': dl_result['disease'],
                    'confidence': dl_result['confidence'],
                    'method': 'Deep Learning Ensemble',
                    'individual_predictions': dl_result.get('individual_predictions', {})
                }
        
        # 4. Knowledge graph prediction
        kg_diagnosis = self.knowledge_graph.get_differential_diagnosis(symptoms_list, top_k=1)
        if kg_diagnosis:
            top_kg = kg_diagnosis[0]
            predictions['knowledge_graph'] = {
                'disease': top_kg['name'],
                'confidence': top_kg['confidence'],
                'method': 'Knowledge Graph',
                'category': top_kg['category'],
                'severity': top_kg['severity']
            }
        
        # Ensemble prediction
        final_prediction = self._ensemble_predictions(predictions)
        
        # Get comprehensive information
        comprehensive_result = self._create_comprehensive_result(
            final_prediction, symptoms_text, predictions
        )
        
        return comprehensive_result
    
    def _extract_symptoms(self, symptoms_text: str) -> List[str]:
        """Extract individual symptoms from text"""
        # Simple keyword extraction (can be enhanced with NLP)
        common_symptoms = [
            'fever', 'cough', 'headache', 'fatigue', 'nausea', 'vomiting',
            'diarrhea', 'chest pain', 'shortness of breath', 'wheezing',
            'sore throat', 'runny nose', 'sneezing', 'body aches', 'chills',
            'dizziness', 'weakness', 'numbness', 'tingling', 'rash',
            'itching', 'swelling', 'joint pain', 'muscle pain', 'back pain',
            'abdominal pain', 'bloating', 'constipation', 'heartburn',
            'anxiety', 'depression', 'stress', 'insomnia', 'appetite loss',
            'weight loss', 'weight gain', 'thirst', 'frequent urination'
        ]
        
        symptoms = []
        text_lower = symptoms_text.lower()
        
        for symptom in common_symptoms:
            if symptom in text_lower:
                symptoms.append(symptom)
        
        return symptoms
    
    def _ensemble_predictions(self, predictions: Dict[str, Dict]) -> Dict[str, Any]:
        """Ensemble predictions from all models"""
        
        disease_votes = defaultdict(float)
        total_weight = 0
        
        for model_name, prediction in predictions.items():
            disease = prediction['disease']
            confidence = prediction['confidence']
            weight = self.model_weights.get(model_name, 0.25)
            
            # Weight the confidence by model weight
            weighted_confidence = confidence * weight
            disease_votes[disease] += weighted_confidence
            total_weight += weight
        
        # Normalize final confidence
        if total_weight > 0 and disease_votes:
            # Get best prediction
            best_disease = max(disease_votes, key=disease_votes.get)
            best_confidence = (disease_votes[best_disease] / total_weight) * 100
            
            # Calculate confidence level
            confidence_level = self._get_confidence_level(best_confidence)
            
            return {
                'disease': best_disease,
                'confidence': best_confidence,
                'confidence_level': confidence_level,
                'ensemble_votes': dict(disease_votes),
                'total_models': len(predictions)
            }
        else:
            return {
                'disease': 'Unknown',
                'confidence': 0.0,
                'confidence_level': 'very_low',
                'ensemble_votes': {},
                'total_models': 0
            }
    
    def _get_confidence_level(self, confidence: float) -> str:
        """Get confidence level based on confidence score"""
        if confidence >= self.confidence_thresholds['high']:
            return 'high'
        elif confidence >= self.confidence_thresholds['medium']:
            return 'medium'
        elif confidence >= self.confidence_thresholds['low']:
            return 'low'
        else:
            return 'very_low'
    
    def _create_comprehensive_result(self, final_prediction: Dict, symptoms_text: str, 
                                   all_predictions: Dict) -> Dict[str, Any]:
        """Create comprehensive result with all information"""
        
        disease = final_prediction['disease']
        
        # Get basic disease information
        basic_info = self.disease_info.get_disease_info(disease)
        
        # Get knowledge graph information
        kg_info = self.knowledge_graph.get_disease_info(disease)
        
        # Get treatment recommendations
        treatment_recommendations = self.knowledge_graph.get_treatment_recommendations(disease)
        
        # Get related conditions
        related_conditions = self.knowledge_graph.find_related_conditions(disease)
        
        # Get differential diagnosis
        symptoms_list = self._extract_symptoms(symptoms_text)
        differential_diagnosis = self.knowledge_graph.get_differential_diagnosis(symptoms_list, top_k=5)
        
        # Create comprehensive result
        result = {
            # Primary prediction
            'primary_prediction': {
                'disease': disease,
                'confidence': final_prediction['confidence'],
                'confidence_level': final_prediction['confidence_level'],
                'method': 'Integrated Ensemble System'
            },
            
            # Model predictions
            'model_predictions': all_predictions,
            'ensemble_details': final_prediction,
            
            # Disease information
            'disease_info': {
                'description': basic_info.get('description', kg_info.get('description', 'No description available')),
                'category': kg_info.get('category', 'Unknown'),
                'severity': kg_info.get('severity', 'Unknown'),
                'symptoms': kg_info.get('symptoms', basic_info.get('symptoms', [])),
                'key_symptoms': basic_info.get('symptoms', [])[:5]  # Top 5 symptoms
            },
            
            # Treatment and care
            'treatment_recommendations': {
                'treatments': treatment_recommendations.get('treatments', []),
                'precautions': treatment_recommendations.get('precautions', []),
                'lifestyle_changes': treatment_recommendations.get('lifestyle_changes', []),
                'follow_up_care': treatment_recommendations.get('follow_up_care', [])
            },
            
            # Additional insights
            'related_conditions': related_conditions[:3],  # Top 3 related conditions
            'differential_diagnosis': differential_diagnosis[:5],  # Top 5 alternatives
            
            # Input analysis
            'input_analysis': {
                'extracted_symptoms': symptoms_list,
                'symptom_count': len(symptoms_list),
                'input_text': symptoms_text
            },
            
            # System information
            'system_info': {
                'models_used': list(all_predictions.keys()),
                'total_models': len(all_predictions),
                'ensemble_method': 'Weighted voting',
                'confidence_thresholds': self.confidence_thresholds
            }
        }
        
        # Add warnings for severe conditions
        if kg_info.get('severity') in ['emergency', 'severe']:
            result['warnings'] = {
                'level': kg_info['severity'],
                'message': self._get_severity_warning(kg_info['severity']),
                'recommendation': 'Seek immediate medical attention'
            }
        
        return result
    
    def _get_severity_warning(self, severity: str) -> str:
        """Get warning message based on severity"""
        warnings = {
            'emergency': 'This condition requires immediate medical attention.',
            'severe': 'This condition is serious and requires prompt medical evaluation.',
            'moderate': 'This condition should be evaluated by a healthcare professional.',
            'mild': 'This condition may resolve with self-care, but consult a doctor if symptoms persist.'
        }
        return warnings.get(severity, 'Consult a healthcare professional for proper diagnosis.')
    
    def get_explanation(self, symptoms_text: str) -> Dict[str, Any]:
        """Get detailed explanation of the prediction process"""
        
        # Get comprehensive prediction
        prediction = self.predict_disease_comprehensive(symptoms_text)
        
        # Create explanation
        explanation = {
            'summary': {
                'input_symptoms': prediction['input_analysis']['extracted_symptoms'],
                'predicted_disease': prediction['primary_prediction']['disease'],
                'confidence': prediction['primary_prediction']['confidence'],
                'confidence_level': prediction['primary_prediction']['confidence_level']
            },
            
            'model_contributions': {},
            'reasoning_process': [],
            'confidence_factors': [],
            'recommendations': []
        }
        
        # Explain model contributions
        for model_name, model_pred in prediction['model_predictions'].items():
            explanation['model_contributions'][model_name] = {
                'prediction': model_pred['disease'],
                'confidence': model_pred['confidence'],
                'weight': self.model_weights.get(model_name, 0.25),
                'contribution': (model_pred['confidence'] * self.model_weights.get(model_name, 0.25)) / 100
            }
        
        # Add reasoning process
        explanation['reasoning_process'] = [
            f"Extracted {len(prediction['input_analysis']['extracted_symptoms'])} symptoms from input",
            f"Analyzed symptoms using {len(prediction['model_predictions'])} different models",
            f"Applied weighted ensemble voting with model weights",
            f"Selected {prediction['primary_prediction']['disease']} with {prediction['primary_prediction']['confidence']:.1f}% confidence"
        ]
        
        # Add confidence factors
        if prediction['primary_prediction']['confidence'] >= 80:
            explanation['confidence_factors'].append("High agreement between multiple models")
        if len(prediction['input_analysis']['extracted_symptoms']) >= 3:
            explanation['confidence_factors'].append("Multiple symptoms provided strong evidence")
        if prediction['disease_info']['category'] != 'Unknown':
            explanation['confidence_factors'].append(f"Disease classified in {prediction['disease_info']['category']} category")
        
        # Add recommendations
        explanation['recommendations'] = prediction['treatment_recommendations']['precautions'][:3]
        
        return explanation
    
    def save_models(self, filepath_prefix: str):
        """Save all trained models"""
        if self.models_trained:
            self.enhanced_analyzer.save_models(f"{filepath_prefix}_enhanced")
            self.deep_learning_predictor.save_models(f"{filepath_prefix}_deep_learning")
        
        self.knowledge_graph.save_knowledge_graph(f"{filepath_prefix}_knowledge_graph.json")
        
        # Save system configuration
        system_config = {
            'model_weights': self.model_weights,
            'confidence_thresholds': self.confidence_thresholds,
            'models_trained': self.models_trained
        }
        
        with open(f"{filepath_prefix}_system_config.json", 'w') as f:
            json.dump(system_config, f, indent=2)
        
        print(f"All models saved with prefix: {filepath_prefix}")
    
    def load_models(self, filepath_prefix: str):
        """Load all trained models"""
        try:
            self.enhanced_analyzer.load_models(f"{filepath_prefix}_enhanced")
            self.deep_learning_predictor.load_models(f"{filepath_prefix}_deep_learning")
            self.knowledge_graph.load_knowledge_graph(f"{filepath_prefix}_knowledge_graph.json")
            
            # Load system configuration
            with open(f"{filepath_prefix}_system_config.json", 'r') as f:
                system_config = json.load(f)
            
            self.model_weights = system_config['model_weights']
            self.confidence_thresholds = system_config['confidence_thresholds']
            self.models_trained = system_config['models_trained']
            
            print(f"All models loaded from prefix: {filepath_prefix}")
            
        except Exception as e:
            print(f"Error loading models: {e}")
            print("Some models may not be available. System will use available components.")

# Usage example
if __name__ == "__main__":
    # Create integrated system
    system = IntegratedPredictionSystem()
    
    # Train all models (this will take some time)
    print("Training all models...")
    system.train_all_models()
    
    # Test comprehensive prediction
    test_symptoms = "I have severe headache, nausea, and sensitivity to light. I also feel fatigued and have been experiencing these symptoms for two days."
    
    result = system.predict_disease_comprehensive(test_symptoms)
    
    print(f"\n=== COMPREHENSIVE PREDICTION RESULTS ===")
    print(f"Predicted Disease: {result['primary_prediction']['disease']}")
    print(f"Confidence: {result['primary_prediction']['confidence']:.2f}%")
    print(f"Confidence Level: {result['primary_prediction']['confidence_level']}")
    print(f"Category: {result['disease_info']['category']}")
    print(f"Severity: {result['disease_info']['severity']}")
    
    print(f"\nSymptoms: {', '.join(result['input_analysis']['extracted_symptoms'])}")
    print(f"Treatments: {', '.join(result['treatment_recommendations']['treatments'][:3])}")
    print(f"Precautions: {', '.join(result['treatment_recommendations']['precautions'][:3])}")
    
    print(f"\n=== MODEL CONTRIBUTIONS ===")
    for model, contrib in result['model_predictions'].items():
        print(f"{model}: {contrib['disease']} ({contrib['confidence']:.1f}%)")
    
    # Get detailed explanation
    explanation = system.get_explanation(test_symptoms)
    print(f"\n=== EXPLANATION ===")
    for step in explanation['reasoning_process']:
        print(f"• {step}")
    
    # Save all models
    system.save_models('integrated_medical_system')
