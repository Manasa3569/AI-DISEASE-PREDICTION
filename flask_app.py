from flask import Flask, render_template, request, jsonify
import os
import sys
import joblib
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

# Add src directory to path
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(BASE_DIR, "src"))

# Import existing modules
from symptom_matcher import DiseasePredictor
from disease_info import DiseaseInfo

# Download NLTK data once
try:
    nltk.data.find('corpora/stopwords')      
    nltk.data.find('corpora/wordnet')
except:
    nltk.download('stopwords')
    nltk.download('wordnet')
    nltk.download('omw-1.4')

# Initialize Flask app
app = Flask(__name__, 
           template_folder='templates',
           static_folder='static')

# Load trained models
try:
    model = joblib.load(os.path.join(BASE_DIR, "models", "disease_model.pkl"))
    vectorizer = joblib.load(os.path.join(BASE_DIR, "models", "vectorizer.pkl"))
    print("Models loaded successfully")
except Exception as e:
    print(f"Error loading models: {e}")
    model = None
    vectorizer = None

# Initialize predictors
rule_predictor = DiseasePredictor()
disease_info = DiseaseInfo()

# Text preprocessing
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    tokens = [w for w in text.split() if w not in stop_words]
    tokens = [lemmatizer.lemmatize(w) for w in tokens]
    return ' '.join(tokens)

def generate_precautions(disease):
    """Generate comprehensive precautions based on disease"""
    precautions_map = {
        'Common Cold': [
            "Get plenty of rest and sleep",
            "Stay hydrated by drinking plenty of fluids",
            "Use saline nasal drops to relieve congestion",
            "Gargle with warm salt water for sore throat",
            "Use over-the-counter cold medications",
            "Wash hands frequently to prevent spread",
            "Avoid close contact with others",
            "Use humidifier to ease congestion"
        ],
        'Flu': [
            "Get plenty of rest and sleep",
            "Stay home to avoid spreading the virus",
            "Drink plenty of fluids to prevent dehydration",
            "Take fever reducers like acetaminophen",
            "Use antiviral medications if prescribed by doctor",
            "Wash hands frequently with soap",
            "Cover mouth and nose when coughing/sneezing",
            "Avoid touching your face, especially eyes, nose, and mouth"
        ],
        'COVID-19': [
            "Isolate yourself immediately",
            "Get tested for COVID-19",
            "Monitor oxygen levels regularly",
            "Stay hydrated and rest",
            "Seek medical attention if difficulty breathing",
            "Inform close contacts for testing",
            "Follow local health guidelines",
            "Use fever-reducing medications if needed"
        ],
        'Migraine': [
            "Rest in a quiet, dark room",
            "Apply cold compress to head",
            "Stay hydrated and avoid caffeine",
            "Practice stress management techniques",
            "Keep a headache diary to identify triggers",
            "Avoid known triggers like certain foods",
            "Take prescription medications as prescribed",
            "Consider relaxation exercises like yoga"
        ],
        'Headache': [
            "Rest in a quiet environment",
            "Apply cold or warm compress to forehead",
            "Stay hydrated throughout the day",
            "Practice good posture",
            "Take regular breaks from screens",
            "Manage stress through relaxation",
            "Take over-the-counter pain relievers",
            "Ensure adequate sleep"
        ],
        'Fever': [
            "Get plenty of rest",
            "Stay hydrated by drinking lots of fluids",
            "Take fever reducers like acetaminophen",
            "Use cool compresses on forehead",
            "Monitor temperature regularly",
            "Wear light clothing",
            "Seek medical help if fever persists >3 days",
            "Avoid heavy blankets"
        ],
        'Pneumonia': [
            "Get immediate medical attention",
            "Take prescribed antibiotics exactly as directed",
            "Get plenty of rest",
            "Drink plenty of fluids",
            "Use humidifier to ease breathing",
            "Monitor breathing and temperature",
            "Avoid smoking and alcohol",
            "Follow up with doctor regularly"
        ],
        'Asthma': [
            "Use inhaler as prescribed",
            "Avoid asthma triggers (dust, pollen, smoke)",
            "Keep rescue inhaler available",
            "Monitor peak flow readings",
            "Avoid cold air and exercise in cold",
            "Use air purifiers if needed",
            "Have an asthma action plan",
            "Take regular medications as prescribed"
        ],
        'Diabetes': [
            "Monitor blood sugar regularly",
            "Take medications exactly as prescribed",
            "Follow diabetic diet plan",
            "Exercise regularly (30 minutes daily)",
            "Check feet daily for sores",
            "Attend regular medical check-ups",
            "Maintain healthy weight",
            "Carry glucose tablets for emergencies"
        ],
        'Hypertension': [
            "Monitor blood pressure regularly",
            "Take medications exactly as prescribed",
            "Follow low-sodium diet",
            "Exercise regularly (30 minutes daily)",
            "Maintain healthy weight",
            "Limit alcohol consumption",
            "Quit smoking",
            "Manage stress through relaxation"
        ],
        'Heart Attack': [
            "Call emergency services immediately",
            "Chew and swallow aspirin if available",
            "Sit or lie down and rest",
            "Loosen tight clothing",
            "Stay calm and wait for medical help",
            "Don't eat or drink anything",
            "Take nitroglycerin if prescribed",
            "Inform someone about your condition"
        ],
        'Stroke': [
            "Call emergency services immediately (FAST protocol)",
            "Note time symptoms started",
            "Stay calm and don't eat or drink",
            "Lie down with head slightly elevated",
            "Keep airway clear if unconscious",
            "Follow medical treatment plan",
            "Attend rehabilitation therapy",
            "Monitor for warning signs"
        ],
        'Arthritis': [
            "Exercise regularly to maintain joint flexibility",
            "Apply heat or cold to affected joints",
            "Maintain healthy weight",
            "Take anti-inflammatory medications as prescribed",
            "Use assistive devices if needed",
            "Try physical therapy",
            "Avoid repetitive joint stress",
            "Use joint protection techniques"
        ],
        'Depression': [
            "Seek professional help from therapist/psychiatrist",
            "Take medications exactly as prescribed",
            "Exercise regularly (even light walking)",
            "Maintain regular sleep schedule",
            "Eat balanced meals regularly",
            "Stay connected with friends and family",
            "Practice stress management techniques",
            "Avoid alcohol and recreational drugs"
        ],
        'Anxiety': [
            "Practice deep breathing exercises",
            "Try meditation or mindfulness",
            "Exercise regularly to reduce tension",
            "Limit caffeine and alcohol",
            "Get adequate sleep",
            "Consider therapy or counseling",
            "Use relaxation techniques",
            "Avoid situations that trigger anxiety"
        ],
        'Gastroenteritis': [
            "Stay hydrated with clear fluids",
            "Rest your digestive system",
            "Start with bland foods (BRAT diet)",
            "Avoid dairy, caffeine, and alcohol",
            "Use oral rehydration solutions",
            "Wash hands frequently",
            "Seek medical help if severe dehydration",
            "Gradually return to normal diet"
        ],
        'Food Poisoning': [
            "Stay hydrated with clear fluids",
            "Rest completely",
            "Start with bland foods",
            "Avoid solid foods initially",
            "Report to local health authorities if severe",
            "Practice food safety",
            "Use oral rehydration solutions",
            "Seek medical attention if symptoms severe"
        ],
        'Ulcer': [
            "Avoid spicy and acidic foods",
            "Eat smaller, more frequent meals",
            "Don't eat close to bedtime",
            "Quit smoking",
            "Limit alcohol consumption",
            "Manage stress effectively",
            "Take medications as prescribed",
            "Avoid NSAIDs unless doctor-approved"
        ]
    }
    
    return precautions_map.get(disease, [
        "Consult with a healthcare professional for proper diagnosis",
        "Get adequate rest and sleep",
        "Stay hydrated by drinking plenty of fluids",
        "Monitor symptoms closely",
        "Follow medical advice and treatment plan",
        "Maintain a healthy lifestyle",
        "Practice good hygiene",
        "Seek immediate help for severe symptoms"
    ])

def generate_medicines(disease):
    """Generate comprehensive medicine recommendations based on disease"""
    medicines_map = {
        'Common Cold': [
            "Acetaminophen (Tylenol) - for fever and pain",
            "Ibuprofen (Advil) - for pain and inflammation",
            "Pseudoephedrine (Sudafed) - for nasal congestion",
            "Diphenhydramine (Benadryl) - for runny nose and sneezing",
            "Dextromethorphan (Robitussin) - for cough suppression",
            "Guaifenesin (Mucinex) - for mucus thinning",
            "Zinc lozenges - may reduce duration",
            "Vitamin C supplements - immune support"
        ],
        'Flu': [
            "Oseltamivir (Tamiflu) - antiviral medication",
            "Zanamivir (Relenza) - inhaled antiviral",
            "Acetaminophen (Tylenol) - for fever and body aches",
            "Ibuprofen (Advil) - for pain and inflammation",
            "Aspirin - for adults only (avoid in children)",
            "Decongestants - for nasal congestion",
            "Cough suppressants - for severe cough",
            "Antiviral eye drops - if eye symptoms"
        ],
        'COVID-19': [
            "Acetaminophen - for fever and pain",
            "Ibuprofen - for body aches (if no contraindications)",
            "Dextromethorphan - for cough",
            "Paxlovid - antiviral (prescription only)",
            "Remdesivir - for severe cases (hospital only)",
            "Dexamethasone - for severe inflammation",
            "Anticoagulants - for blood clot prevention",
            "Monoclonal antibodies - for high-risk patients"
        ],
        'Migraine': [
            "Sumatriptan (Imitrex) - triptan medication",
            "Rizatriptan (Maxalt) - triptan medication",
            "Eletriptan (Relpax) - triptan medication",
            "Propranolol - for prevention",
            "Topiramate - for prevention",
            "Acetaminophen - for mild pain",
            "NSAIDs - for moderate pain",
            "Anti-nausea medications - for associated symptoms",
            "Preventive medications - for chronic migraines"
        ],
        'Headache': [
            "Acetaminophen (Tylenol) - first-line treatment",
            "Ibuprofen (Advil) - for tension headaches",
            "Aspirin - for mild to moderate headaches",
            "Naproxen (Aleve) - for longer-lasting relief",
            "Caffeine - can enhance pain relief",
            "Muscle relaxants - for tension headaches",
            "Triptans - for severe headaches",
            "Preventive medications - for chronic headaches"
        ],
        'Fever': [
            "Acetaminophen (Tylenol) - first choice for fever",
            "Ibuprofen (Advil) - for fever with inflammation",
            "Aspirin - for adults (avoid in children)",
            "Naproxen (Aleve) - for longer duration",
            "Diclofenac (Voltaren) - for severe fever",
            "Electrolyte solutions - for dehydration",
            "Antibiotics - only if bacterial infection",
            "Cooling patches - for comfort"
        ],
        'Pneumonia': [
            "Amoxicillin - first-line antibiotic",
            "Azithromycin - for atypical pneumonia",
            "Doxycycline - alternative antibiotic",
            "Levofloxacin - for resistant cases",
            "Acetaminophen - for fever control",
            "Cough suppressants - for severe cough",
            "Expectorants - to help clear mucus",
            "Oxygen therapy - for severe cases",
            "Intravenous antibiotics - for hospital treatment"
        ],
        'Asthma': [
            "Albuterol (Proventil) - rescue inhaler",
            "Levalbuterol (Xopenex) - rescue inhaler",
            "Fluticasone - inhaled corticosteroid",
            "Budesonide - maintenance inhaler",
            "Montelukast (Singulair) - leukotriene modifier",
            "Theophylline - for severe cases",
            "Prednisone - oral steroid for flare-ups",
            "Omalizumab - for allergic asthma"
        ],
        'Diabetes': [
            "Metformin - first-line oral medication",
            "Insulin - for type 1 or advanced type 2",
            "Sulfonylureas - stimulate insulin production",
            "DPP-4 inhibitors - help lower blood sugar",
            "SGLT2 inhibitors - help remove sugar via urine",
            "GLP-1 agonists - help insulin production",
            "Blood pressure medications - for kidney protection",
            "Statins - for cholesterol management"
        ],
        'Hypertension': [
            "Lisinopril - ACE inhibitor",
            "Losartan - ARB medication",
            "Amlodipine - calcium channel blocker",
            "Hydrochlorothiazide - diuretic",
            "Metoprolol - beta blocker",
            "Atenolol - beta blocker",
            "Aspirin - for cardiovascular protection",
            "Statins - for cholesterol management"
        ],
        'Heart Attack': [
            "Aspirin - immediate treatment",
            "Nitroglycerin - for chest pain",
            "Beta blockers - to reduce heart workload",
            "ACE inhibitors - to prevent remodeling",
            "Statins - to lower cholesterol",
            "Antiplatelet medications - to prevent clots",
            "Anticoagulants - to prevent new clots"
        ],
        'Stroke': [
            "tPA (tissue plasminogen activator) - clot buster",
            "Aspirin - to prevent further clotting",
            "Clopidogrel - antiplatelet medication",
            "Statins - for cholesterol management",
            "Blood pressure medications - for control",
            "Diabetes medications - if diabetic",
            "Anticoagulants - for certain stroke types"
        ],
        'Arthritis': [
            "NSAIDs (Ibuprofen, Naproxen) - for pain and inflammation",
            "DMARDs (Methotrexate) - for rheumatoid arthritis",
            "Biologics - for severe rheumatoid arthritis",
            "Corticosteroids - for inflammation control",
            "Topical analgesics - for localized pain",
            "Joint injections - for severe pain",
            "Supplements (Glucosamine) - may help some patients",
            "Physical therapy - for joint function"
        ],
        'Depression': [
            "SSRIs (Fluoxetine, Sertraline) - first-line long-term treatment",
            "SNRIs (Venlafaxine, Duloxetine) - alternative long-term treatment",
            "Tricyclic antidepressants - for severe cases",
            "MAO inhibitors - for treatment-resistant cases",
            "Bupropion - for depression with fatigue",
            "Mirtazapine - for depression with insomnia",
            "Anxiolytics - for associated anxiety",
            "Sleep aids - for associated insomnia",
            "Stimulants - for depression with fatigue"
        ],
        'Anxiety': [
            "SSRIs - first-line long-term treatment",
            "SNRIs - alternative long-term treatment",
            "Benzodiazepines - for short-term relief",
            "Buspirone - non-addictive option",
            "Beta blockers - for physical symptoms",
            "Hydroxyzine - for as-needed anxiety",
            "Pregabalin - for generalized anxiety",
            "Sleep medications - for associated insomnia"
        ],
        'Gastroenteritis': [
            "Oral rehydration solutions - for dehydration",
            "Anti-nausea medications (Ondansetron)",
            "Anti-diarrheal medications (Loperamide)",
            "Antibiotics - only for bacterial cases",
            "Probiotics - to restore gut flora",
            "Zinc supplements - to reduce duration",
            "Electrolyte drinks - for mild dehydration",
            "Bismuth subsalicylate - for symptom relief"
        ],
        'Food Poisoning': [
            "Oral rehydration solutions - for dehydration",
            "Anti-nausea medications",
            "Anti-diarrheal medications",
            "Antibiotics - for certain bacterial infections",
            "Probiotics - to restore gut health",
            "Activated charcoal - for certain toxin types",
            "Zinc supplements - to aid recovery"
        ],
        'Ulcer': [
            "Proton pump inhibitors (Omeprazole) - to reduce acid",
            "H2 blockers (Ranitidine) - to reduce acid",
            "Antacids - for immediate relief",
            "Antibiotics - for H. pylori infection",
            "Sucralfate - for ulcer protection",
            "Misoprostol - to prevent NSAID ulcers"
        ]
    }
    
    return medicines_map.get(disease, [
        "Consult with healthcare provider for proper medication",
        "Over-the-counter pain relievers (acetaminophen, ibuprofen)",
        "Prescription medications as needed",
        "Fever reducers (acetaminophen, ibuprofen)",
        "Anti-inflammatory drugs (NSAIDs)",
        "Symptom-specific medications",
        "Antibiotics if bacterial infection suspected",
        "Supportive care medications"
    ])

def get_alternative_predictions(symptoms_text, primary_disease, primary_confidence):
    """Get alternative disease predictions with confidence scores"""
    alternatives = []
    
    # Common alternative conditions based on symptom patterns
    symptom_disease_map = {
        'fever': ['Flu', 'COVID-19', 'Common Cold', 'Pneumonia', 'Heat Exhaustion'],
        'headache': ['Migraine', 'Tension Headache', 'Sinusitis', 'Hypertension', 'Meningitis'],
        'chest pain': ['Heart Attack', 'Angina', 'Pneumonia', 'GERD', 'Anxiety'],
        'cough': ['Common Cold', 'Flu', 'COVID-19', 'Bronchitis', 'Pneumonia'],
        'nausea': ['Food Poisoning', 'Migraine', 'Gastroenteritis', 'Pregnancy', 'Anxiety'],
        'fatigue': ['Anemia', 'Depression', 'Hypothyroidism', 'Chronic Fatigue Syndrome', 'Diabetes'],
        'joint pain': ['Arthritis', 'Lupus', 'Fibromyalgia', 'Gout', 'Injury'],
        'shortness of breath': ['Asthma', 'Heart Attack', 'Anxiety', 'Pneumonia', 'COVID-19'],
        'skin rash': ['Allergies', 'Eczema', 'Psoriasis', 'Viral Infection', 'Drug Reaction'],
        'muscle pain': ['Flu', 'Fibromyalgia', 'Overexertion', 'Vitamin Deficiency', 'Lyme Disease']
    }
    
    symptoms_lower = symptoms_text.lower()
    disease_scores = {}
    
    # Score diseases based on symptom matches
    for symptom, diseases in symptom_disease_map.items():
        if symptom in symptoms_lower:
            for disease in diseases:
                if disease != primary_disease:  # Don't include the primary disease
                    if disease not in disease_scores:
                        disease_scores[disease] = 0
                    disease_scores[disease] += 1
    
    # Generate confidence scores for alternatives
    max_score = max(disease_scores.values()) if disease_scores else 1
    
    for disease, score in disease_scores.items():
        # Calculate confidence based on symptom matches and reduce from primary confidence
        base_confidence = (score / max_score) * 50  # Max 50% for alternatives
        final_confidence = max(10, base_confidence - (primary_confidence * 0.2))  # Reduce based on primary confidence
        
        alternatives.append({
            'disease': disease,
            'confidence': round(final_confidence, 1)
        })
    
    # Sort by confidence and take top 5
    alternatives.sort(key=lambda x: x['confidence'], reverse=True)
    
    return alternatives[:5]

@app.route('/')
def index():
    """Serve the main landing page"""
    return render_template('main.html')

@app.route('/symptoms')
def symptoms():
    """Serve the symptoms input page"""
    return render_template('symptoms.html')

@app.route('/results')
def results():
    """Serve the results page"""
    return render_template('results.html')

@app.route('/predict', methods=['POST'])
def predict():
    """Handle disease prediction requests"""
    try:
        data = request.get_json()
        
        if not data:
            return jsonify({'error': 'No data provided'}), 400
        
        # Extract symptoms
        symptoms = data.get('symptoms', [])
        text = data.get('text', '')
        
        # Process checkbox symptoms (these are already clean and complete)
        checkbox_symptoms = [s.strip().lower() for s in symptoms if s.strip()]
        
        # Process text input symptoms - extract individual words
        text_symptoms = []
        if text.strip():
            # Extract symptoms from text using the symptom matcher
            text_processed = rule_predictor.preprocess_text(text)
            text_words = text_processed.split()
            text_symptoms = text_words
        
        # For checkbox symptoms, use them as complete phrases
        # For text symptoms, use individual words
        all_symptoms = checkbox_symptoms + text_symptoms
        
        # Create combined text for text-based prediction
        combined_symptoms = ' '.join([text] + symptoms).strip()
        
        if not checkbox_symptoms and not text.strip():
            return jsonify({'error': 'No symptoms provided'}), 400
        
        # Primary prediction using checkbox symptoms (most accurate)
        rule_pred = "Unknown"
        rule_score = 0
        
        if checkbox_symptoms:
            # Use checkbox symptoms directly for best accuracy
            best_disease = "Unknown"
            best_score = 0
            best_confidence = 0.0
            
            for disease, disease_symptoms in rule_predictor.disease_symptoms.items():
                score = rule_predictor.calculate_symptom_match_score(checkbox_symptoms, disease_symptoms)
                
                # Calculate confidence using the same logic
                if score == 0:
                    confidence = 0.0
                elif score == 1:
                    confidence = 25.0
                elif score == 2:
                    confidence = 45.0
                elif score == 3:
                    confidence = 65.0
                elif score == 4:
                    confidence = 80.0
                else:
                    confidence = min(92.0, 75.0 + (score - 4) * 5)
                
                if score >= 3:
                    confidence += min(5.0, score * 0.5)
                
                confidence = min(95.0, confidence)
                
                if score > best_score:
                    best_score = score
                    best_disease = disease
                    best_confidence = confidence
            
            rule_pred = best_disease
            rule_score = best_confidence
        
        # Fallback to text-based prediction if no checkbox symptoms
        if not checkbox_symptoms and text.strip():
            text_pred, text_score = rule_predictor.predict_disease(combined_symptoms)
            if text_score > rule_score:
                rule_pred = text_pred
                rule_score = text_score
        
        # ML prediction (if available)
        ml_pred = None
        ml_conf = 0
        if model and vectorizer:
            try:
                vec = vectorizer.transform([preprocess_text(combined_symptoms)])
                ml_pred = model.predict(vec)[0]
                ml_conf = model.predict_proba(vec)[0].max() * 100
            except Exception as e:
                print(f"ML prediction error: {e}")
        
        # Choose best prediction with more realistic threshold
        if rule_score >= 20:  # Lower threshold to catch more matches
            final_pred = rule_pred
            final_conf = rule_score
            method = "Rule-Based Analysis"
        else:
            final_pred = ml_pred or rule_pred
            final_conf = ml_conf or rule_score
            method = "Machine Learning"
        
        # Ensure minimum confidence for display
        if final_conf < 15:
            final_conf = 15.0  # Minimum confidence for user experience
        
        # Get disease information
        disease_data = disease_info.get_disease_info(final_pred)
        
        # Generate precautions and medicines based on disease
        precautions = generate_precautions(final_pred)
        medicines = generate_medicines(final_pred)
        
        # Get alternative predictions (top 5)
        alternative_predictions = get_alternative_predictions(combined_symptoms, final_pred, final_conf)
        
        # Debug print
        print(f"Disease: {final_pred}")
        print(f"Precautions count: {len(precautions)}")
        print(f"Medicines count: {len(medicines)}")
        print(f"Alternatives: {len(alternative_predictions)}")
        
        # Prepare response
        response = {
            'disease': final_pred,
            'confidence': round(final_conf, 1),
            'accuracy': round(final_conf, 1),  # Keep for compatibility
            'description': disease_data.get('description', 'No description available'),
            'key_symptoms': disease_data.get('symptoms', []),
            'precautions': precautions,
            'medicines': medicines,
            'treatment_tips': medicines,  # Alternative name for medicines
            'method': method,
            'alternative_conditions': alternative_predictions,
            'medical_disclaimer': 'This AI assistant provides guidance based on symptom analysis but is not a substitute for professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare provider for medical concerns.'
        }
        
        return jsonify(response)
        
    except Exception as e:
        print(f"Prediction error: {e}")
        return jsonify({'error': 'An error occurred during prediction'}), 500

@app.route('/health')
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'models_loaded': model is not None and vectorizer is not None,
        'rule_predictor_ready': True,
        'disease_info_ready': True
    })

if __name__ == '__main__':
    print("Starting AI Medical Chatbot Flask Server...")
    print("Models loaded:", model is not None and vectorizer is not None)
    print("Server running on http://localhost:5000")
    # Run in debug mode for development
    app.run(debug=True, host='0.0.0.0', port=5000)
