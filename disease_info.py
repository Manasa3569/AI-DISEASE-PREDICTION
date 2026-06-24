class DiseaseInfo:
    def __init__(self):
        self.disease_database = {
            'Dengue': {
                'description': 'Dengue is a mosquito-borne viral infection causing flu-like illness and potentially severe complications.',
                'symptoms': [
                    'High fever (101-104°F)',
                    'Severe headache',
                    'Pain behind eyes',
                    'Joint and muscle pain',
                    'Skin rash',
                    'Mild bleeding'
                ],
                'causes': 'Transmitted through bite of infected Aedes mosquitoes',
                'treatment': [
                    'Rest and fluids',
                    'Fever reducers (acetaminophen)',
                    'Hospitalization in severe cases'
                ],
                'prevention': [
                    'Use mosquito repellent',
                    'Wear protective clothing',
                    'Eliminate standing water',
                    'Use mosquito nets'
                ],
                'when_seek_care': [
                    'High fever > 103°F',
                    'Severe pain',
                    'Bleeding symptoms',
                    'Difficulty breathing'
                ]
            },
            'Psoriasis': {
                'description': 'Psoriasis is a chronic autoimmune condition that causes skin cells to multiply rapidly.',
                'symptoms': [
                    'Red, scaly skin patches',
                    'Dry, cracked skin',
                    'Itching and burning',
                    'Joint pain',
                    'Thickened nails',
                    'Silver-white scales'
                ],
                'causes': 'Autoimmune condition; genetic factors; triggered by stress, infections, or medications',
                'treatment': [
                    'Topical corticosteroids',
                    'Phototherapy (light therapy)',
                    'Systemic medications',
                    'Moisturizers and emollients'
                ],
                'prevention': [
                    'Avoid triggers',
                    'Manage stress',
                    'Maintain healthy lifestyle',
                    'Regular medical follow-up'
                ],
                'when_seek_care': [
                    'Severe pain',
                    'Widespread rash',
                    'Joint swelling',
                    'Signs of infection'
                ]
            },
            'Common Cold': {
                'description': 'The common cold is a viral infection of the nose and throat.',
                'symptoms': [
                    'Runny or stuffy nose',
                    'Sore throat',
                    'Cough',
                    'Sneezing',
                    'Mild body aches',
                    'Low-grade fever',
                    'Watery eyes'
                ],
                'causes': 'Rhinoviruses and other viruses; spread through respiratory droplets',
                'treatment': [
                    'Rest and hydration',
                    'Over-the-counter cold medications',
                    'Decongestants',
                    'Pain relievers'
                ],
                'prevention': [
                    'Frequent hand washing',
                    'Avoid close contact with sick people',
                    'Clean surfaces regularly',
                    'Maintain healthy immune system'
                ],
                'when_seek_care': [
                    'High fever',
                    'Symptoms lasting >10 days',
                    'Severe headache',
                    'Difficulty breathing'
                ]
            },
            'Bronchial Asthma': {
                'description': 'Asthma is a chronic condition that causes airways to narrow and swell.',
                'symptoms': [
                    'Shortness of breath',
                    'Wheezing',
                    'Chest tightness',
                    'Cough (especially at night)',
                    'Difficulty speaking',
                    'Anxiety or panic'
                ],
                'causes': 'Genetic factors; environmental triggers; allergens; respiratory infections',
                'treatment': [
                    'Inhalers (bronchodilators)',
                    'Inhaled corticosteroids',
                    'Oral medications',
                    'Allergy medications',
                    'Avoiding triggers'
                ],
                'prevention': [
                    'Identify and avoid triggers',
                    'Use air purifiers',
                    'Regular exercise',
                    'Maintain healthy weight'
                ],
                'when_seek_care': [
                    'Severe breathlessness',
                    'Blue lips or fingernails',
                    'Inability to speak full sentences',
                    'No relief from rescue inhaler'
                ]
            },
            'Typhoid': {
                'description': 'Typhoid fever is a bacterial infection caused by Salmonella Typhi.',
                'symptoms': [
                    'High fever (103-104°F)',
                    'Abdominal pain',
                    'Constipation or diarrhea',
                    'Weakness and fatigue',
                    'Headache',
                    'Loss of appetite',
                    'Rose-colored spots'
                ],
                'causes': 'Contaminated food and water; poor sanitation',
                'treatment': [
                    'Antibiotic therapy',
                    'IV fluids for dehydration',
                    'Hospitalization in severe cases',
                    'Nutritional support'
                ],
                'prevention': [
                    'Vaccination',
                    'Safe food handling',
                    'Clean drinking water',
                    'Proper sanitation'
                ],
                'when_seek_care': [
                    'Persistent high fever',
                    'Severe abdominal pain',
                    'Confusion or delirium',
                    'Signs of intestinal bleeding'
                ]
            },
            'diabetes': {
                'description': 'Diabetes is a chronic condition affecting how body processes blood sugar.',
                'symptoms': [
                    'Frequent urination',
                    'Excessive thirst',
                    'Unexplained weight loss',
                    'Extreme hunger',
                    'Fatigue',
                    'Blurred vision',
                    'Slow-healing sores'
                ],
                'causes': 'Insufficient insulin production or insulin resistance; genetic and lifestyle factors',
                'treatment': [
                    'Insulin therapy',
                    'Oral medications',
                    'Blood sugar monitoring',
                    'Diet management',
                    'Regular exercise'
                ],
                'prevention': [
                    'Maintain healthy weight',
                    'Regular physical activity',
                    'Balanced diet',
                    'Regular health checkups'
                ],
                'when_seek_care': [
                    'Blood sugar >250 mg/dL',
                    'Ketones in urine',
                    'Fruity-smelling breath',
                    'Unconsciousness'
                ]
            },
            'Fungal infection': {
                'description': 'Fungal infections are caused by various types of fungi affecting skin, nails, or internal organs.',
                'symptoms': [
                    'Red, itchy rash',
                    'Bumps or blisters',
                    'Cracked or peeling skin',
                    'Discolored patches',
                    'Nail changes',
                    'Scaling or flaking'
                ],
                'causes': 'Fungal spores; warm, moist environments; weakened immune system',
                'treatment': [
                    'Antifungal medications',
                    'Topical creams',
                    'Oral antifungals',
                    'Keeping area dry and clean'
                ],
                'prevention': [
                    'Keep skin dry',
                    'Avoid sharing personal items',
                    'Wear breathable clothing',
                    'Practice good hygiene'
                ],
                'when_seek_care': [
                    'Rapidly spreading rash',
                    'Fever or chills',
                    'Severe pain',
                    'Signs of infection'
                ]
            },
            'Chicken pox': {
                'description': 'Chickenpox is a highly contagious viral infection causing itchy rash.',
                'symptoms': [
                    'Itchy blister-like rash',
                    'Fever',
                    'Headache',
                    'Fatigue',
                    'Loss of appetite',
                    'Fluid-filled blisters',
                    'Crusts and scabs'
                ],
                'causes': 'Varicella-zoster virus; highly contagious through direct contact',
                'treatment': [
                    'Calamine lotion for itching',
                    'Fever reducers',
                    'Antiviral medications',
                    'Rest and hydration'
                ],
                'prevention': [
                    'Vaccination',
                    'Avoid infected individuals',
                    'Practice good hygiene',
                    'Isolate when infected'
                ],
                'when_seek_care': [
                    'High fever >102°F',
                    'Rash near eyes',
                    'Confusion or disorientation',
                    'Difficulty walking'
                ]
            },
            'Pneumonia': {
                'description': 'Pneumonia is an infection that inflames air sacs in one or both lungs.',
                'symptoms': [
                    'Chest pain',
                    'Productive cough',
                    'Fever and chills',
                    'Shortness of breath',
                    'Fatigue',
                    'Confusion (especially in elderly)',
                    'Sweating'
                ],
                'causes': 'Bacterial, viral, or fungal infections; aspiration; weakened immune system',
                'treatment': [
                    'Antibiotics (for bacterial)',
                    'Antiviral medications',
                    'Oxygen therapy',
                    'Hospitalization for severe cases'
                ],
                'prevention': [
                    'Pneumonia vaccination',
                    'Flu vaccination',
                    'Good hygiene practices',
                    'Not smoking'
                ],
                'when_seek_care': [
                    'Chest pain with breathing',
                    'Blue lips or fingernails',
                    'High fever >103°F',
                    'Confusion or delirium'
                ]
            },
            'Migraine': {
                'description': 'Migraine is a neurological condition causing severe recurring headaches.',
                'symptoms': [
                    'Severe throbbing headache',
                    'Nausea and vomiting',
                    'Light sensitivity',
                    'Sound sensitivity',
                    'Visual disturbances (aura)',
                    'Dizziness',
                    'Fatigue'
                ],
                'causes': 'Genetic factors; hormonal changes; certain foods; stress; environmental triggers',
                'treatment': [
                    'Triptans',
                    'Preventive medications',
                    'Pain relievers',
                    'Rest in dark, quiet room'
                ],
                'prevention': [
                    'Identify and avoid triggers',
                    'Regular sleep schedule',
                    'Stress management',
                    'Regular exercise'
                ],
                'when_seek_care': [
                    'Worst headache ever',
                    'Fever with headache',
                    'Neck stiffness',
                    'Confusion or fainting'
                ]
            },
            'Arthritis': {
                'description': 'Arthritis is inflammation of one or more joints causing pain and stiffness.',
                'symptoms': [
                    'Joint pain and swelling',
                    'Stiffness (especially morning)',
                    'Reduced range of motion',
                    'Redness and warmth',
                    'Fatigue',
                    'Joint deformity (advanced)'
                ],
                'causes': 'Autoimmune conditions; wear and tear; infections; genetic factors',
                'treatment': [
                    'Anti-inflammatory medications',
                    'Physical therapy',
                    'Joint replacement surgery',
                    'Lifestyle modifications'
                ],
                'prevention': [
                    'Maintain healthy weight',
                    'Regular exercise',
                    'Protect joints from injury',
                    'Avoid repetitive stress'
                ],
                'when_seek_care': [
                    'Sudden severe pain',
                    'Joint swelling with fever',
                    'Inability to move joint',
                    'Signs of infection'
                ]
            },
            'Allergy': {
                'description': 'Allergies are immune system reactions to normally harmless substances.',
                'symptoms': [
                    'Sneezing',
                    'Itchy, watery eyes',
                    'Runny nose',
                    'Hives or rash',
                    'Swelling',
                    'Coughing',
                    'Wheezing'
                ],
                'causes': 'Pollen, dust mites, pet dander, certain foods, insect stings',
                'treatment': [
                    'Antihistamines',
                    'Decongestants',
                    'Nasal sprays',
                    'Allergy shots (immunotherapy)'
                ],
                'prevention': [
                    'Avoid known allergens',
                    'Use air purifiers',
                    'Keep windows closed during high pollen',
                    'Regular cleaning'
                ],
                'when_seek_care': [
                    'Difficulty breathing',
                    'Swelling of face/throat',
                    'Anaphylaxis symptoms',
                    'Severe allergic reaction'
                ]
            },
            'Hypertension': {
                'description': 'Hypertension (high blood pressure) is a condition where blood force against artery walls is too high.',
                'symptoms': [
                    'Often no symptoms',
                    'Headaches',
                    'Shortness of breath',
                    'Nosebleeds',
                    'Vision changes',
                    'Dizziness',
                    'Chest pain'
                ],
                'causes': 'Genetic factors; diet; stress; lack of exercise; smoking; obesity',
                'treatment': [
                    'Lifestyle changes',
                    'Blood pressure medications',
                    'Regular monitoring',
                    'Stress reduction'
                ],
                'prevention': [
                    'Maintain healthy weight',
                    'Regular exercise',
                    'Low sodium diet',
                    'Limit alcohol',
                    'No smoking'
                ],
                'when_seek_care': [
                    'Blood pressure >180/120',
                    'Severe headache',
                    'Chest pain',
                    'Vision problems'
                ]
            },
            'Jaundice': {
                'description': 'Jaundice is yellowing of skin and eyes due to high bilirubin levels.',
                'symptoms': [
                    'Yellow skin and eyes',
                    'Dark urine',
                    'Pale stools',
                    'Itching',
                    'Abdominal pain',
                    'Fatigue',
                    'Fever'
                ],
                'causes': 'Liver conditions; gallstones; hepatitis; hemolysis; medications',
                'treatment': [
                    'Treat underlying cause',
                    'Medications',
                    'Phototherapy',
                    'Liver transplant (severe cases)'
                ],
                'prevention': [
                    'Vaccination for hepatitis',
                    'Limit alcohol',
                    'Healthy diet',
                    'Avoid liver toxins'
                ],
                'when_seek_care': [
                    'Severe abdominal pain',
                    'High fever',
                    'Confusion',
                    'Yellowing worsening rapidly'
                ]
            },
            'Malaria': {
                'description': 'Malaria is a parasitic infection transmitted by infected mosquitoes.',
                'symptoms': [
                    'Cyclical fever patterns',
                    'Chills and sweating',
                    'Headache',
                    'Muscle pain',
                    'Fatigue',
                    'Nausea and vomiting',
                    'Anemia'
                ],
                'causes': 'Plasmodium parasite; infected Anopheles mosquitoes',
                'treatment': [
                    'Antimalarial medications',
                    'IV fluids',
                    'Blood transfusion (severe cases)',
                    'Supportive care'
                ],
                'prevention': [
                    'Mosquito nets',
                    'Insect repellents',
                    'Prophylactic medications',
                    'Eliminate breeding sites'
                ],
                'when_seek_care': [
                    'High fever',
                    'Severe chills',
                    'Confusion',
                    'Difficulty breathing',
                    'Seizures'
                ]
            },
            'Impetigo': {
                'description': 'Impetigo is a common and highly contagious skin infection.',
                'symptoms': [
                    'Red sores',
                    'Honey-colored crusts',
                    'Itching',
                    'Fluid-filled blisters',
                    'Swollen lymph nodes',
                    'Skin rash',
                    'Mild fever'
                ],
                'causes': 'Bacterial infection (Staph or Strep); skin breaks; insect bites',
                'treatment': [
                    'Antibiotic ointments',
                    'Oral antibiotics',
                    'Keeping area clean',
                    'Isolation to prevent spread'
                ],
                'prevention': [
                    'Good hygiene',
                    'Treat cuts and scrapes promptly',
                    'Avoid sharing personal items',
                    'Regular hand washing'
                ],
                'when_seek_care': [
                    'Rapidly spreading rash',
                    'Fever',
                    'Pain',
                    'Signs of infection'
                ]
            },
            'Acne': {
                'description': 'Acne is a skin condition causing pimples, blackheads, and whiteheads.',
                'symptoms': [
                    'Pimples',
                    'Blackheads',
                    'Whiteheads',
                    'Oily skin',
                    'Redness',
                    'Scarring',
                    'Cysts (severe)'
                ],
                'causes': 'Excess oil production; dead skin cells; bacteria; hormones; genetics',
                'treatment': [
                    'Topical treatments',
                    'Oral antibiotics',
                    'Hormonal therapy',
                    'Proper skin care'
                ],
                'prevention': [
                    'Regular cleansing',
                    'Non-comedogenic products',
                    'Avoid touching face',
                    'Healthy diet'
                ],
                'when_seek_care': [
                    'Severe painful cysts',
                    'Widespread infection',
                    'Scarring concerns',
                    'Emotional distress'
                ]
            },
            'Varicose Veins': {
                'description': 'Varicose veins are enlarged, twisted veins usually in legs.',
                'symptoms': [
                    'Blue or dark purple veins',
                    'Swollen ankles',
                    'Aching or heavy feeling in legs',
                    'Itching around veins',
                    'Skin discoloration',
                    'Leg cramps',
                    'Swelling'
                ],
                'causes': 'Weak or damaged valves; genetics; pregnancy; obesity; prolonged standing',
                'treatment': [
                    'Compression stockings',
                    'Sclerotherapy',
                    'Laser treatment',
                    'Surgery (severe cases)',
                    'Lifestyle changes'
                ],
                'prevention': [
                    'Regular exercise',
                    'Maintain healthy weight',
                    'Avoid prolonged standing',
                    'Elevate legs when resting'
                ],
                'when_seek_care': [
                    'Severe pain',
                    'Skin changes',
                    'Ulcers or sores',
                    'Bleeding'
                ]
            },
            'Cervical spondylosis': {
                'description': 'Age-related wear and tear affecting neck vertebrae and discs.',
                'symptoms': [
                    'Neck pain and stiffness',
                    'Headache',
                    'Shoulder pain',
                    'Arm numbness or weakness',
                    'Limited neck movement',
                    'Balance problems',
                    'Grinding sound with neck movement'
                ],
                'causes': 'Degenerative changes; herniated discs; bone spurs; ligament stiffness',
                'treatment': [
                    'Physical therapy',
                    'Pain medications',
                    'Neck brace',
                    'Corticosteroid injections',
                    'Surgery (severe cases)'
                ],
                'prevention': [
                    'Good posture',
                    'Regular exercise',
                    'Ergonomic workspace',
                    'Avoid prolonged neck positions'
                ],
                'when_seek_care': [
                    'Severe pain',
                    'Arm weakness',
                    'Balance problems',
                    'Loss of bladder/bowel control'
                ]
            },
            'Dimorphic Hemorrhoids': {
                'description': 'Swollen veins in rectum and anus causing pain and bleeding.',
                'symptoms': [
                    'Pain or discomfort',
                    'Bleeding during bowel movements',
                    'Itching or irritation',
                    'Swelling around anus',
                    'Lump near anus',
                    'Mucus discharge'
                ],
                'causes': 'Straining during bowel movements; chronic constipation; pregnancy; aging',
                'treatment': [
                    'Over-the-counter creams',
                    'Sitz baths',
                    'Fiber supplements',
                    'Minimally invasive procedures',
                    'Surgery (severe cases)'
                ],
                'prevention': [
                    'High fiber diet',
                    'Plenty of water',
                    'Regular exercise',
                    'Avoid straining'
                ],
                'when_seek_care': [
                    'Heavy bleeding',
                    'Severe pain',
                    'Fever',
                    'Lump that doesnt improve'
                ]
            },
            'urinary tract infection': {
                'description': 'Infection in urinary system causing pain and urinary changes.',
                'symptoms': [
                    'Burning during urination',
                    'Frequent urination',
                    'Urgent need to urinate',
                    'Cloudy or bloody urine',
                    'Pelvic pain',
                    'Strong odor',
                    'Low-grade fever'
                ],
                'causes': 'Bacteria (E. coli); sexual activity; poor hygiene; catheter use',
                'treatment': [
                    'Antibiotics',
                    'Increased fluid intake',
                    'Pain relievers',
                    'Urinary analgesics'
                ],
                'prevention': [
                    'Plenty of water',
                    'Urinate after sex',
                    'Proper hygiene',
                    'Cranberry supplements'
                ],
                'when_seek_care': [
                    'High fever',
                    'Severe pain',
                    'Blood in urine',
                    'Back pain'
                ]
            },
            'drug reaction': {
                'description': 'Adverse reaction to medications causing various symptoms.',
                'symptoms': [
                    'Skin rash',
                    'Hives',
                    'Itching',
                    'Swelling',
                    'Fever',
                    'Breathing difficulty',
                    'Nausea and vomiting'
                ],
                'causes': 'Allergic reaction; medication side effects; drug interactions',
                'treatment': [
                    'Discontinue offending drug',
                    'Antihistamines',
                    'Corticosteroids',
                    'Emergency care for severe reactions'
                ],
                'prevention': [
                    'Inform doctors of allergies',
                    'Read medication side effects',
                    'Avoid drug interactions',
                    'Medical alert bracelet'
                ],
                'when_seek_care': [
                    'Difficulty breathing',
                    'Swelling of face/throat',
                    'Rapid heartbeat',
                    'Fainting'
                ]
            },
            'peptic ulcer disease': {
                'description': 'Open sores developing on stomach lining or small intestine.',
                'symptoms': [
                    'Burning stomach pain',
                    'Bloating',
                    'Heartburn',
                    'Nausea',
                    'Vomiting',
                    'Dark or tarry stools',
                    'Unexplained weight loss'
                ],
                'causes': 'H. pylori infection; NSAID use; excessive acid production; stress',
                'treatment': [
                    'Acid reducers',
                    'Antibiotics (for H. pylori)',
                    'Protective medications',
                    'Lifestyle modifications'
                ],
                'prevention': [
                    'Limit NSAIDs',
                    'Manage stress',
                    'Avoid spicy foods',
                    'Quit smoking'
                ],
                'when_seek_care': [
                    'Severe pain',
                    'Vomiting blood',
                    'Black stools',
                    'Difficulty swallowing'
                ]
            },
            'gastroesophageal reflux disease': {
                'description': 'Chronic condition where stomach acid flows back into esophagus.',
                'symptoms': [
                    'Heartburn',
                    'Chest pain',
                    'Acid regurgitation',
                    'Difficulty swallowing',
                    'Chronic cough',
                    'Sore throat',
                    'Hoarseness'
                ],
                'causes': 'Weak lower esophageal sphincter; obesity; pregnancy; hiatal hernia',
                'treatment': [
                    'Antacids',
                    'H2 blockers',
                    'Proton pump inhibitors',
                    'Lifestyle changes',
                    'Surgery (severe cases)'
                ],
                'prevention': [
                    'Maintain healthy weight',
                    'Avoid trigger foods',
                    'Elevate head when sleeping',
                    'Eat smaller meals'
                ],
                'when_seek_care': [
                    'Severe chest pain',
                    'Difficulty swallowing',
                    'Unexplained weight loss',
                    'Choking sensation'
                ]
            }
        }
    
    def get_disease_info(self, disease_name):
        """Get comprehensive information about a disease"""
        return self.disease_database.get(disease_name, {
            'description': 'Information about this disease is not available.',
            'symptoms': [],
            'causes': 'Unknown',
            'treatment': [],
            'prevention': [],
            'when_seek_care': []
        })
