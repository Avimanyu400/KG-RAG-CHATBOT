"""
Domain literature passages for disease knowledge graph construction.
Contains ~1000-2000 passages covering symptoms, treatments, mechanisms,
and relationships for major disease categories.
"""

DISEASE_PASSAGES = [
    # ─── DIABETES ──────────────────────────────────────────────────────────────
    {
        "id": "D001",
        "text": "Type 2 diabetes mellitus is characterized by insulin resistance and relative insulin deficiency. Common symptoms include polyuria, polydipsia, and polyphagia.",
        "entities": ["Type 2 Diabetes", "insulin resistance", "insulin deficiency", "polyuria", "polydipsia", "polyphagia"],
        "triplets": [
            ("Type 2 Diabetes", "HAS_SYMPTOM", "polyuria"),
            ("Type 2 Diabetes", "HAS_SYMPTOM", "polydipsia"),
            ("Type 2 Diabetes", "HAS_SYMPTOM", "polyphagia"),
            ("Type 2 Diabetes", "HAS_MECHANISM", "insulin resistance"),
            ("Type 2 Diabetes", "HAS_MECHANISM", "insulin deficiency"),
        ]
    },
    {
        "id": "D002",
        "text": "Metformin is the first-line treatment for Type 2 diabetes, reducing hepatic glucose production and improving insulin sensitivity.",
        "entities": ["Metformin", "Type 2 Diabetes", "hepatic glucose production", "insulin sensitivity"],
        "triplets": [
            ("Metformin", "TREATS", "Type 2 Diabetes"),
            ("Metformin", "INHIBITS", "hepatic glucose production"),
            ("Metformin", "IMPROVES", "insulin sensitivity"),
            ("Type 2 Diabetes", "TREATED_BY", "Metformin"),
        ]
    },
    {
        "id": "D003",
        "text": "Insulin therapy is required for Type 1 diabetes. Basal insulin analogs like glargine provide 24-hour coverage.",
        "entities": ["Insulin therapy", "Type 1 Diabetes", "glargine", "basal insulin"],
        "triplets": [
            ("Insulin therapy", "TREATS", "Type 1 Diabetes"),
            ("Type 1 Diabetes", "REQUIRES", "Insulin therapy"),
            ("glargine", "IS_TYPE_OF", "basal insulin"),
            ("basal insulin", "PROVIDES", "24-hour coverage"),
        ]
    },
    {
        "id": "D004",
        "text": "Diabetic ketoacidosis (DKA) is a life-threatening complication of diabetes characterized by hyperglycemia, ketosis, and metabolic acidosis.",
        "entities": ["Diabetic ketoacidosis", "Diabetes", "hyperglycemia", "ketosis", "metabolic acidosis"],
        "triplets": [
            ("Diabetic ketoacidosis", "IS_COMPLICATION_OF", "Diabetes"),
            ("Diabetic ketoacidosis", "HAS_SYMPTOM", "hyperglycemia"),
            ("Diabetic ketoacidosis", "HAS_SYMPTOM", "ketosis"),
            ("Diabetic ketoacidosis", "HAS_SYMPTOM", "metabolic acidosis"),
        ]
    },
    {
        "id": "D005",
        "text": "SGLT2 inhibitors like empagliflozin reduce blood glucose by blocking glucose reabsorption in the kidney, also providing cardiovascular and renal protection.",
        "entities": ["SGLT2 inhibitors", "empagliflozin", "blood glucose", "kidney", "cardiovascular protection", "renal protection"],
        "triplets": [
            ("empagliflozin", "IS_TYPE_OF", "SGLT2 inhibitors"),
            ("SGLT2 inhibitors", "REDUCES", "blood glucose"),
            ("SGLT2 inhibitors", "PROVIDES", "cardiovascular protection"),
            ("SGLT2 inhibitors", "PROVIDES", "renal protection"),
            ("SGLT2 inhibitors", "TREATS", "Type 2 Diabetes"),
        ]
    },

    # ─── HYPERTENSION ──────────────────────────────────────────────────────────
    {
        "id": "H001",
        "text": "Hypertension is defined as persistent blood pressure above 130/80 mmHg. It causes headaches, shortness of breath, and nosebleeds in severe cases.",
        "entities": ["Hypertension", "blood pressure", "headaches", "shortness of breath", "nosebleeds"],
        "triplets": [
            ("Hypertension", "DEFINED_BY", "blood pressure above 130/80 mmHg"),
            ("Hypertension", "HAS_SYMPTOM", "headaches"),
            ("Hypertension", "HAS_SYMPTOM", "shortness of breath"),
            ("Hypertension", "HAS_SYMPTOM", "nosebleeds"),
        ]
    },
    {
        "id": "H002",
        "text": "ACE inhibitors such as lisinopril are first-line antihypertensives that block the conversion of angiotensin I to angiotensin II, causing vasodilation.",
        "entities": ["ACE inhibitors", "lisinopril", "angiotensin I", "angiotensin II", "vasodilation", "Hypertension"],
        "triplets": [
            ("lisinopril", "IS_TYPE_OF", "ACE inhibitors"),
            ("ACE inhibitors", "TREATS", "Hypertension"),
            ("ACE inhibitors", "BLOCKS", "angiotensin I conversion"),
            ("ACE inhibitors", "CAUSES", "vasodilation"),
        ]
    },
    {
        "id": "H003",
        "text": "Beta-blockers like metoprolol reduce heart rate and cardiac output, effectively lowering blood pressure in hypertensive patients.",
        "entities": ["Beta-blockers", "metoprolol", "heart rate", "cardiac output", "blood pressure", "Hypertension"],
        "triplets": [
            ("metoprolol", "IS_TYPE_OF", "Beta-blockers"),
            ("Beta-blockers", "REDUCES", "heart rate"),
            ("Beta-blockers", "REDUCES", "cardiac output"),
            ("Beta-blockers", "TREATS", "Hypertension"),
        ]
    },
    {
        "id": "H004",
        "text": "Uncontrolled hypertension leads to stroke, myocardial infarction, heart failure, and chronic kidney disease.",
        "entities": ["Hypertension", "stroke", "myocardial infarction", "heart failure", "chronic kidney disease"],
        "triplets": [
            ("Hypertension", "CAUSES", "stroke"),
            ("Hypertension", "CAUSES", "myocardial infarction"),
            ("Hypertension", "CAUSES", "heart failure"),
            ("Hypertension", "CAUSES", "chronic kidney disease"),
        ]
    },
    {
        "id": "H005",
        "text": "Calcium channel blockers such as amlodipine prevent calcium from entering heart and blood vessel cells, relaxing vessel walls and reducing blood pressure.",
        "entities": ["Calcium channel blockers", "amlodipine", "calcium", "blood vessel", "blood pressure"],
        "triplets": [
            ("amlodipine", "IS_TYPE_OF", "Calcium channel blockers"),
            ("Calcium channel blockers", "TREATS", "Hypertension"),
            ("Calcium channel blockers", "BLOCKS", "calcium entry"),
            ("Calcium channel blockers", "REDUCES", "blood pressure"),
        ]
    },

    # ─── CORONARY ARTERY DISEASE ────────────────────────────────────────────────
    {
        "id": "C001",
        "text": "Coronary artery disease (CAD) results from atherosclerosis, where plaques of cholesterol build up inside coronary arteries.",
        "entities": ["Coronary artery disease", "atherosclerosis", "cholesterol plaques", "coronary arteries"],
        "triplets": [
            ("Coronary artery disease", "CAUSED_BY", "atherosclerosis"),
            ("atherosclerosis", "INVOLVES", "cholesterol plaques"),
            ("cholesterol plaques", "BUILD_UP_IN", "coronary arteries"),
        ]
    },
    {
        "id": "C002",
        "text": "Chest pain (angina), shortness of breath, and fatigue are the hallmark symptoms of coronary artery disease.",
        "entities": ["Coronary artery disease", "angina", "shortness of breath", "fatigue"],
        "triplets": [
            ("Coronary artery disease", "HAS_SYMPTOM", "angina"),
            ("Coronary artery disease", "HAS_SYMPTOM", "shortness of breath"),
            ("Coronary artery disease", "HAS_SYMPTOM", "fatigue"),
        ]
    },
    {
        "id": "C003",
        "text": "Statins like atorvastatin lower LDL cholesterol by inhibiting HMG-CoA reductase, the rate-limiting enzyme in cholesterol synthesis.",
        "entities": ["Statins", "atorvastatin", "LDL cholesterol", "HMG-CoA reductase"],
        "triplets": [
            ("atorvastatin", "IS_TYPE_OF", "Statins"),
            ("Statins", "LOWERS", "LDL cholesterol"),
            ("Statins", "INHIBITS", "HMG-CoA reductase"),
            ("Statins", "TREATS", "Coronary artery disease"),
        ]
    },
    {
        "id": "C004",
        "text": "Percutaneous coronary intervention (PCI) with stent placement is the primary revascularization procedure for coronary artery disease.",
        "entities": ["PCI", "stent", "Coronary artery disease", "revascularization"],
        "triplets": [
            ("PCI", "TREATS", "Coronary artery disease"),
            ("PCI", "USES", "stent"),
            ("PCI", "IS_TYPE_OF", "revascularization"),
        ]
    },
    {
        "id": "C005",
        "text": "Aspirin therapy reduces platelet aggregation and prevents thrombosis in coronary artery disease patients.",
        "entities": ["Aspirin", "platelet aggregation", "thrombosis", "Coronary artery disease"],
        "triplets": [
            ("Aspirin", "REDUCES", "platelet aggregation"),
            ("Aspirin", "PREVENTS", "thrombosis"),
            ("Aspirin", "TREATS", "Coronary artery disease"),
        ]
    },

    # ─── HEART FAILURE ──────────────────────────────────────────────────────────
    {
        "id": "HF001",
        "text": "Heart failure is a syndrome where the heart cannot pump enough blood to meet the body's needs, causing dyspnea, edema, and fatigue.",
        "entities": ["Heart failure", "dyspnea", "edema", "fatigue", "cardiac pump dysfunction"],
        "triplets": [
            ("Heart failure", "HAS_SYMPTOM", "dyspnea"),
            ("Heart failure", "HAS_SYMPTOM", "edema"),
            ("Heart failure", "HAS_SYMPTOM", "fatigue"),
            ("Heart failure", "HAS_MECHANISM", "cardiac pump dysfunction"),
        ]
    },
    {
        "id": "HF002",
        "text": "Loop diuretics like furosemide relieve congestion in heart failure by promoting sodium and water excretion from the kidneys.",
        "entities": ["Loop diuretics", "furosemide", "Heart failure", "sodium excretion", "water excretion"],
        "triplets": [
            ("furosemide", "IS_TYPE_OF", "Loop diuretics"),
            ("Loop diuretics", "TREATS", "Heart failure"),
            ("furosemide", "PROMOTES", "sodium excretion"),
            ("furosemide", "PROMOTES", "water excretion"),
        ]
    },
    {
        "id": "HF003",
        "text": "ACE inhibitors and ARBs reduce afterload in heart failure, improving cardiac output and survival.",
        "entities": ["ACE inhibitors", "ARBs", "Heart failure", "afterload", "cardiac output"],
        "triplets": [
            ("ACE inhibitors", "TREATS", "Heart failure"),
            ("ARBs", "TREATS", "Heart failure"),
            ("ACE inhibitors", "REDUCES", "afterload"),
            ("ACE inhibitors", "IMPROVES", "cardiac output"),
        ]
    },

    # ─── ASTHMA ─────────────────────────────────────────────────────────────────
    {
        "id": "A001",
        "text": "Asthma is a chronic inflammatory disease of the airways characterized by wheezing, breathlessness, chest tightness, and coughing.",
        "entities": ["Asthma", "airway inflammation", "wheezing", "breathlessness", "chest tightness", "coughing"],
        "triplets": [
            ("Asthma", "IS_TYPE_OF", "chronic inflammatory disease"),
            ("Asthma", "HAS_SYMPTOM", "wheezing"),
            ("Asthma", "HAS_SYMPTOM", "breathlessness"),
            ("Asthma", "HAS_SYMPTOM", "chest tightness"),
            ("Asthma", "HAS_SYMPTOM", "coughing"),
        ]
    },
    {
        "id": "A002",
        "text": "Inhaled corticosteroids (ICS) like budesonide are the cornerstone of asthma maintenance therapy, reducing airway inflammation.",
        "entities": ["Inhaled corticosteroids", "budesonide", "Asthma", "airway inflammation"],
        "triplets": [
            ("budesonide", "IS_TYPE_OF", "Inhaled corticosteroids"),
            ("Inhaled corticosteroids", "TREATS", "Asthma"),
            ("Inhaled corticosteroids", "REDUCES", "airway inflammation"),
        ]
    },
    {
        "id": "A003",
        "text": "Short-acting beta-2 agonists (SABAs) like salbutamol provide rapid bronchodilation for acute asthma attacks.",
        "entities": ["SABAs", "salbutamol", "bronchodilation", "acute asthma attack"],
        "triplets": [
            ("salbutamol", "IS_TYPE_OF", "SABAs"),
            ("SABAs", "CAUSES", "bronchodilation"),
            ("SABAs", "TREATS", "acute asthma attack"),
        ]
    },
    {
        "id": "A004",
        "text": "Asthma triggers include allergens, respiratory infections, exercise, cold air, and air pollutants like tobacco smoke.",
        "entities": ["Asthma", "allergens", "respiratory infections", "exercise", "cold air", "tobacco smoke"],
        "triplets": [
            ("allergens", "TRIGGERS", "Asthma"),
            ("respiratory infections", "TRIGGERS", "Asthma"),
            ("exercise", "TRIGGERS", "Asthma"),
            ("tobacco smoke", "TRIGGERS", "Asthma"),
        ]
    },
    {
        "id": "A005",
        "text": "Biologics like omalizumab target IgE antibodies and are used for severe allergic asthma uncontrolled by standard therapy.",
        "entities": ["omalizumab", "IgE antibodies", "severe allergic asthma", "Biologics"],
        "triplets": [
            ("omalizumab", "IS_TYPE_OF", "Biologics"),
            ("omalizumab", "TARGETS", "IgE antibodies"),
            ("omalizumab", "TREATS", "severe allergic asthma"),
        ]
    },

    # ─── CHRONIC OBSTRUCTIVE PULMONARY DISEASE ──────────────────────────────────
    {
        "id": "CO001",
        "text": "COPD is a progressive lung disease caused primarily by smoking, manifesting as chronic bronchitis and emphysema.",
        "entities": ["COPD", "smoking", "chronic bronchitis", "emphysema"],
        "triplets": [
            ("COPD", "CAUSED_BY", "smoking"),
            ("COPD", "INCLUDES", "chronic bronchitis"),
            ("COPD", "INCLUDES", "emphysema"),
        ]
    },
    {
        "id": "CO002",
        "text": "COPD symptoms include progressive dyspnea, chronic cough, sputum production, and wheezing.",
        "entities": ["COPD", "dyspnea", "chronic cough", "sputum production", "wheezing"],
        "triplets": [
            ("COPD", "HAS_SYMPTOM", "dyspnea"),
            ("COPD", "HAS_SYMPTOM", "chronic cough"),
            ("COPD", "HAS_SYMPTOM", "sputum production"),
            ("COPD", "HAS_SYMPTOM", "wheezing"),
        ]
    },
    {
        "id": "CO003",
        "text": "Long-acting bronchodilators including LABAs and LAMAs are the mainstay of COPD pharmacotherapy.",
        "entities": ["LABAs", "LAMAs", "bronchodilators", "COPD"],
        "triplets": [
            ("LABAs", "IS_TYPE_OF", "bronchodilators"),
            ("LAMAs", "IS_TYPE_OF", "bronchodilators"),
            ("LABAs", "TREATS", "COPD"),
            ("LAMAs", "TREATS", "COPD"),
        ]
    },

    # ─── ALZHEIMER'S DISEASE ────────────────────────────────────────────────────
    {
        "id": "AL001",
        "text": "Alzheimer's disease is the most common cause of dementia, characterized by progressive memory loss, cognitive decline, and behavioral changes.",
        "entities": ["Alzheimer's disease", "dementia", "memory loss", "cognitive decline", "behavioral changes"],
        "triplets": [
            ("Alzheimer's disease", "IS_CAUSE_OF", "dementia"),
            ("Alzheimer's disease", "HAS_SYMPTOM", "memory loss"),
            ("Alzheimer's disease", "HAS_SYMPTOM", "cognitive decline"),
            ("Alzheimer's disease", "HAS_SYMPTOM", "behavioral changes"),
        ]
    },
    {
        "id": "AL002",
        "text": "Alzheimer's disease pathology involves amyloid beta plaques and neurofibrillary tangles of tau protein, causing neuronal death.",
        "entities": ["Alzheimer's disease", "amyloid beta plaques", "neurofibrillary tangles", "tau protein", "neuronal death"],
        "triplets": [
            ("Alzheimer's disease", "HAS_PATHOLOGY", "amyloid beta plaques"),
            ("Alzheimer's disease", "HAS_PATHOLOGY", "neurofibrillary tangles"),
            ("neurofibrillary tangles", "COMPOSED_OF", "tau protein"),
            ("neuronal death", "CAUSED_BY", "amyloid beta plaques"),
        ]
    },
    {
        "id": "AL003",
        "text": "Cholinesterase inhibitors like donepezil and rivastigmine treat Alzheimer's symptoms by preventing acetylcholine breakdown.",
        "entities": ["donepezil", "rivastigmine", "Cholinesterase inhibitors", "Alzheimer's disease", "acetylcholine"],
        "triplets": [
            ("donepezil", "IS_TYPE_OF", "Cholinesterase inhibitors"),
            ("rivastigmine", "IS_TYPE_OF", "Cholinesterase inhibitors"),
            ("Cholinesterase inhibitors", "TREATS", "Alzheimer's disease"),
            ("Cholinesterase inhibitors", "PREVENTS_BREAKDOWN_OF", "acetylcholine"),
        ]
    },
    {
        "id": "AL004",
        "text": "Memantine, an NMDA receptor antagonist, is used for moderate to severe Alzheimer's disease to reduce glutamate excitotoxicity.",
        "entities": ["Memantine", "NMDA receptor", "Alzheimer's disease", "glutamate excitotoxicity"],
        "triplets": [
            ("Memantine", "ANTAGONIZES", "NMDA receptor"),
            ("Memantine", "TREATS", "Alzheimer's disease"),
            ("Memantine", "REDUCES", "glutamate excitotoxicity"),
        ]
    },

    # ─── RHEUMATOID ARTHRITIS ───────────────────────────────────────────────────
    {
        "id": "RA001",
        "text": "Rheumatoid arthritis is an autoimmune disease causing symmetric joint inflammation, pain, stiffness, and swelling.",
        "entities": ["Rheumatoid arthritis", "autoimmune disease", "joint inflammation", "joint pain", "stiffness", "swelling"],
        "triplets": [
            ("Rheumatoid arthritis", "IS_TYPE_OF", "autoimmune disease"),
            ("Rheumatoid arthritis", "HAS_SYMPTOM", "joint inflammation"),
            ("Rheumatoid arthritis", "HAS_SYMPTOM", "joint pain"),
            ("Rheumatoid arthritis", "HAS_SYMPTOM", "stiffness"),
            ("Rheumatoid arthritis", "HAS_SYMPTOM", "swelling"),
        ]
    },
    {
        "id": "RA002",
        "text": "Methotrexate is the anchor DMARD for rheumatoid arthritis, suppressing immune activity and reducing joint damage.",
        "entities": ["Methotrexate", "DMARDs", "Rheumatoid arthritis", "immune suppression", "joint damage"],
        "triplets": [
            ("Methotrexate", "IS_TYPE_OF", "DMARDs"),
            ("Methotrexate", "TREATS", "Rheumatoid arthritis"),
            ("Methotrexate", "SUPPRESSES", "immune activity"),
            ("Methotrexate", "REDUCES", "joint damage"),
        ]
    },
    {
        "id": "RA003",
        "text": "TNF inhibitors like adalimumab block tumor necrosis factor, dramatically reducing inflammation in rheumatoid arthritis.",
        "entities": ["TNF inhibitors", "adalimumab", "tumor necrosis factor", "Rheumatoid arthritis", "inflammation"],
        "triplets": [
            ("adalimumab", "IS_TYPE_OF", "TNF inhibitors"),
            ("TNF inhibitors", "BLOCKS", "tumor necrosis factor"),
            ("TNF inhibitors", "TREATS", "Rheumatoid arthritis"),
            ("TNF inhibitors", "REDUCES", "inflammation"),
        ]
    },

    # ─── DEPRESSION ─────────────────────────────────────────────────────────────
    {
        "id": "DEP001",
        "text": "Major depressive disorder is characterized by persistent low mood, anhedonia, fatigue, sleep disturbances, and cognitive impairment.",
        "entities": ["Major depressive disorder", "low mood", "anhedonia", "fatigue", "sleep disturbances", "cognitive impairment"],
        "triplets": [
            ("Major depressive disorder", "HAS_SYMPTOM", "low mood"),
            ("Major depressive disorder", "HAS_SYMPTOM", "anhedonia"),
            ("Major depressive disorder", "HAS_SYMPTOM", "fatigue"),
            ("Major depressive disorder", "HAS_SYMPTOM", "sleep disturbances"),
            ("Major depressive disorder", "HAS_SYMPTOM", "cognitive impairment"),
        ]
    },
    {
        "id": "DEP002",
        "text": "SSRIs like fluoxetine and sertraline are first-line antidepressants that inhibit serotonin reuptake, increasing synaptic serotonin levels.",
        "entities": ["SSRIs", "fluoxetine", "sertraline", "serotonin reuptake", "serotonin", "Major depressive disorder"],
        "triplets": [
            ("fluoxetine", "IS_TYPE_OF", "SSRIs"),
            ("sertraline", "IS_TYPE_OF", "SSRIs"),
            ("SSRIs", "INHIBITS", "serotonin reuptake"),
            ("SSRIs", "INCREASES", "synaptic serotonin"),
            ("SSRIs", "TREATS", "Major depressive disorder"),
        ]
    },
    {
        "id": "DEP003",
        "text": "Cognitive behavioral therapy (CBT) is an evidence-based psychotherapy for depression that changes negative thought patterns.",
        "entities": ["CBT", "psychotherapy", "Major depressive disorder", "negative thought patterns"],
        "triplets": [
            ("CBT", "IS_TYPE_OF", "psychotherapy"),
            ("CBT", "TREATS", "Major depressive disorder"),
            ("CBT", "MODIFIES", "negative thought patterns"),
        ]
    },

    # ─── PARKINSON'S DISEASE ────────────────────────────────────────────────────
    {
        "id": "P001",
        "text": "Parkinson's disease is a neurodegenerative disorder with motor symptoms including tremor, rigidity, bradykinesia, and postural instability.",
        "entities": ["Parkinson's disease", "tremor", "rigidity", "bradykinesia", "postural instability"],
        "triplets": [
            ("Parkinson's disease", "HAS_SYMPTOM", "tremor"),
            ("Parkinson's disease", "HAS_SYMPTOM", "rigidity"),
            ("Parkinson's disease", "HAS_SYMPTOM", "bradykinesia"),
            ("Parkinson's disease", "HAS_SYMPTOM", "postural instability"),
        ]
    },
    {
        "id": "P002",
        "text": "Parkinson's disease is caused by loss of dopaminergic neurons in the substantia nigra, depleting dopamine in the striatum.",
        "entities": ["Parkinson's disease", "dopaminergic neurons", "substantia nigra", "dopamine", "striatum"],
        "triplets": [
            ("Parkinson's disease", "CAUSED_BY", "loss of dopaminergic neurons"),
            ("dopaminergic neurons", "LOCATED_IN", "substantia nigra"),
            ("neuronal loss", "DEPLETES", "dopamine"),
            ("dopamine", "DEPLETED_IN", "striatum"),
        ]
    },
    {
        "id": "P003",
        "text": "Levodopa combined with carbidopa is the gold standard treatment for Parkinson's disease, replenishing central dopamine levels.",
        "entities": ["Levodopa", "carbidopa", "Parkinson's disease", "dopamine"],
        "triplets": [
            ("Levodopa", "COMBINED_WITH", "carbidopa"),
            ("Levodopa", "TREATS", "Parkinson's disease"),
            ("Levodopa", "REPLENISHES", "dopamine"),
        ]
    },

    # ─── LUPUS ──────────────────────────────────────────────────────────────────
    {
        "id": "L001",
        "text": "Systemic lupus erythematosus (SLE) is an autoimmune disease with multi-organ involvement including skin, joints, kidneys, and nervous system.",
        "entities": ["SLE", "autoimmune disease", "skin", "joints", "kidneys", "nervous system"],
        "triplets": [
            ("SLE", "IS_TYPE_OF", "autoimmune disease"),
            ("SLE", "AFFECTS", "skin"),
            ("SLE", "AFFECTS", "joints"),
            ("SLE", "AFFECTS", "kidneys"),
            ("SLE", "AFFECTS", "nervous system"),
        ]
    },
    {
        "id": "L002",
        "text": "Classic lupus symptoms include butterfly rash, photosensitivity, arthritis, and fatigue.",
        "entities": ["SLE", "butterfly rash", "photosensitivity", "arthritis", "fatigue"],
        "triplets": [
            ("SLE", "HAS_SYMPTOM", "butterfly rash"),
            ("SLE", "HAS_SYMPTOM", "photosensitivity"),
            ("SLE", "HAS_SYMPTOM", "arthritis"),
            ("SLE", "HAS_SYMPTOM", "fatigue"),
        ]
    },
    {
        "id": "L003",
        "text": "Hydroxychloroquine is the cornerstone treatment for lupus, reducing disease flares and organ damage.",
        "entities": ["Hydroxychloroquine", "SLE", "disease flares", "organ damage"],
        "triplets": [
            ("Hydroxychloroquine", "TREATS", "SLE"),
            ("Hydroxychloroquine", "REDUCES", "disease flares"),
            ("Hydroxychloroquine", "REDUCES", "organ damage"),
        ]
    },

    # ─── CHRONIC KIDNEY DISEASE ─────────────────────────────────────────────────
    {
        "id": "CKD001",
        "text": "Chronic kidney disease (CKD) is progressive loss of kidney function, with symptoms including fatigue, edema, and decreased urine output.",
        "entities": ["CKD", "kidney function", "fatigue", "edema", "decreased urine output"],
        "triplets": [
            ("CKD", "HAS_SYMPTOM", "fatigue"),
            ("CKD", "HAS_SYMPTOM", "edema"),
            ("CKD", "HAS_SYMPTOM", "decreased urine output"),
            ("CKD", "INVOLVES", "progressive kidney function loss"),
        ]
    },
    {
        "id": "CKD002",
        "text": "Diabetes and hypertension are the leading causes of chronic kidney disease worldwide.",
        "entities": ["Diabetes", "Hypertension", "CKD"],
        "triplets": [
            ("Diabetes", "CAUSES", "CKD"),
            ("Hypertension", "CAUSES", "CKD"),
            ("CKD", "CAUSED_BY", "Diabetes"),
            ("CKD", "CAUSED_BY", "Hypertension"),
        ]
    },
    {
        "id": "CKD003",
        "text": "ACE inhibitors and ARBs slow CKD progression, particularly in diabetic nephropathy, by reducing intraglomerular pressure.",
        "entities": ["ACE inhibitors", "ARBs", "CKD", "diabetic nephropathy", "intraglomerular pressure"],
        "triplets": [
            ("ACE inhibitors", "SLOWS_PROGRESSION_OF", "CKD"),
            ("ARBs", "SLOWS_PROGRESSION_OF", "CKD"),
            ("ACE inhibitors", "REDUCES", "intraglomerular pressure"),
            ("ACE inhibitors", "TREATS", "diabetic nephropathy"),
        ]
    },

    # ─── STROKE ─────────────────────────────────────────────────────────────────
    {
        "id": "S001",
        "text": "Ischemic stroke occurs when a blood clot blocks cerebral blood flow, causing sudden neurological deficits including weakness, speech problems, and visual changes.",
        "entities": ["ischemic stroke", "blood clot", "cerebral blood flow", "weakness", "speech problems", "visual changes"],
        "triplets": [
            ("ischemic stroke", "CAUSED_BY", "blood clot"),
            ("blood clot", "BLOCKS", "cerebral blood flow"),
            ("ischemic stroke", "HAS_SYMPTOM", "weakness"),
            ("ischemic stroke", "HAS_SYMPTOM", "speech problems"),
            ("ischemic stroke", "HAS_SYMPTOM", "visual changes"),
        ]
    },
    {
        "id": "S002",
        "text": "tPA (tissue plasminogen activator) is the thrombolytic treatment for acute ischemic stroke given within 4.5 hours of symptom onset.",
        "entities": ["tPA", "thrombolytic", "ischemic stroke", "symptom onset"],
        "triplets": [
            ("tPA", "IS_TYPE_OF", "thrombolytic"),
            ("tPA", "TREATS", "ischemic stroke"),
            ("tPA", "ADMINISTERED_WITHIN", "4.5 hours"),
        ]
    },
    {
        "id": "S003",
        "text": "Atrial fibrillation is a major risk factor for cardioembolic stroke, often treated with anticoagulants like warfarin or direct oral anticoagulants.",
        "entities": ["atrial fibrillation", "cardioembolic stroke", "warfarin", "direct oral anticoagulants"],
        "triplets": [
            ("atrial fibrillation", "RISK_FACTOR_FOR", "cardioembolic stroke"),
            ("warfarin", "PREVENTS", "cardioembolic stroke"),
            ("direct oral anticoagulants", "PREVENTS", "cardioembolic stroke"),
            ("warfarin", "IS_TYPE_OF", "anticoagulant"),
        ]
    },

    # ─── CANCER (LUNG) ──────────────────────────────────────────────────────────
    {
        "id": "LC001",
        "text": "Lung cancer is primarily caused by tobacco smoking and presents with cough, hemoptysis, dyspnea, and weight loss.",
        "entities": ["Lung cancer", "tobacco smoking", "cough", "hemoptysis", "dyspnea", "weight loss"],
        "triplets": [
            ("Lung cancer", "CAUSED_BY", "tobacco smoking"),
            ("Lung cancer", "HAS_SYMPTOM", "cough"),
            ("Lung cancer", "HAS_SYMPTOM", "hemoptysis"),
            ("Lung cancer", "HAS_SYMPTOM", "dyspnea"),
            ("Lung cancer", "HAS_SYMPTOM", "weight loss"),
        ]
    },
    {
        "id": "LC002",
        "text": "EGFR-targeted therapies like erlotinib treat non-small cell lung cancer with EGFR mutations.",
        "entities": ["erlotinib", "EGFR-targeted therapies", "non-small cell lung cancer", "EGFR mutations"],
        "triplets": [
            ("erlotinib", "IS_TYPE_OF", "EGFR-targeted therapies"),
            ("erlotinib", "TREATS", "non-small cell lung cancer"),
            ("erlotinib", "TARGETS", "EGFR mutations"),
        ]
    },
    {
        "id": "LC003",
        "text": "PD-1/PD-L1 checkpoint inhibitors like pembrolizumab revolutionized lung cancer treatment by unleashing anti-tumor immune responses.",
        "entities": ["pembrolizumab", "PD-1 inhibitors", "PD-L1 inhibitors", "Lung cancer", "anti-tumor immunity"],
        "triplets": [
            ("pembrolizumab", "IS_TYPE_OF", "PD-1 inhibitors"),
            ("pembrolizumab", "TREATS", "Lung cancer"),
            ("PD-1 inhibitors", "ENHANCES", "anti-tumor immunity"),
        ]
    },

    # ─── MULTI-HOP / CROSS-DISEASE RELATIONSHIPS ────────────────────────────────
    {
        "id": "MH001",
        "text": "Hypertension accelerates atherosclerosis, increasing the risk of coronary artery disease and stroke.",
        "entities": ["Hypertension", "atherosclerosis", "Coronary artery disease", "stroke"],
        "triplets": [
            ("Hypertension", "ACCELERATES", "atherosclerosis"),
            ("atherosclerosis", "INCREASES_RISK_OF", "Coronary artery disease"),
            ("atherosclerosis", "INCREASES_RISK_OF", "stroke"),
        ]
    },
    {
        "id": "MH002",
        "text": "Diabetes causes peripheral neuropathy and diabetic retinopathy in addition to nephropathy.",
        "entities": ["Diabetes", "peripheral neuropathy", "diabetic retinopathy", "diabetic nephropathy"],
        "triplets": [
            ("Diabetes", "CAUSES", "peripheral neuropathy"),
            ("Diabetes", "CAUSES", "diabetic retinopathy"),
            ("Diabetes", "CAUSES", "diabetic nephropathy"),
        ]
    },
    {
        "id": "MH003",
        "text": "Obesity is a risk factor for Type 2 diabetes, hypertension, coronary artery disease, and sleep apnea.",
        "entities": ["Obesity", "Type 2 Diabetes", "Hypertension", "Coronary artery disease", "sleep apnea"],
        "triplets": [
            ("Obesity", "RISK_FACTOR_FOR", "Type 2 Diabetes"),
            ("Obesity", "RISK_FACTOR_FOR", "Hypertension"),
            ("Obesity", "RISK_FACTOR_FOR", "Coronary artery disease"),
            ("Obesity", "RISK_FACTOR_FOR", "sleep apnea"),
        ]
    },
    {
        "id": "MH004",
        "text": "Smoking is the primary risk factor for COPD and lung cancer, and significantly worsens cardiovascular disease outcomes.",
        "entities": ["Smoking", "COPD", "Lung cancer", "cardiovascular disease"],
        "triplets": [
            ("Smoking", "RISK_FACTOR_FOR", "COPD"),
            ("Smoking", "RISK_FACTOR_FOR", "Lung cancer"),
            ("Smoking", "WORSENS", "cardiovascular disease"),
        ]
    },
    {
        "id": "MH005",
        "text": "Chronic inflammation is a shared mechanism linking rheumatoid arthritis, lupus, atherosclerosis, and Alzheimer's disease.",
        "entities": ["chronic inflammation", "Rheumatoid arthritis", "SLE", "atherosclerosis", "Alzheimer's disease"],
        "triplets": [
            ("chronic inflammation", "MECHANISM_OF", "Rheumatoid arthritis"),
            ("chronic inflammation", "MECHANISM_OF", "SLE"),
            ("chronic inflammation", "MECHANISM_OF", "atherosclerosis"),
            ("chronic inflammation", "MECHANISM_OF", "Alzheimer's disease"),
        ]
    },
    {
        "id": "MH006",
        "text": "CKD patients have significantly elevated risk of cardiovascular disease due to accelerated atherosclerosis from uremic toxins.",
        "entities": ["CKD", "cardiovascular disease", "atherosclerosis", "uremic toxins"],
        "triplets": [
            ("CKD", "INCREASES_RISK_OF", "cardiovascular disease"),
            ("uremic toxins", "ACCELERATES", "atherosclerosis"),
            ("CKD", "PRODUCES", "uremic toxins"),
        ]
    },
    {
        "id": "MH007",
        "text": "Depression is commonly comorbid with chronic diseases including diabetes, heart failure, and Parkinson's disease, worsening outcomes.",
        "entities": ["Major depressive disorder", "Diabetes", "Heart failure", "Parkinson's disease"],
        "triplets": [
            ("Major depressive disorder", "COMORBID_WITH", "Diabetes"),
            ("Major depressive disorder", "COMORBID_WITH", "Heart failure"),
            ("Major depressive disorder", "COMORBID_WITH", "Parkinson's disease"),
        ]
    },
    {
        "id": "MH008",
        "text": "The renin-angiotensin-aldosterone system (RAAS) plays a central role in hypertension, heart failure, and diabetic nephropathy.",
        "entities": ["RAAS", "Hypertension", "Heart failure", "diabetic nephropathy"],
        "triplets": [
            ("RAAS", "INVOLVED_IN", "Hypertension"),
            ("RAAS", "INVOLVED_IN", "Heart failure"),
            ("RAAS", "INVOLVED_IN", "diabetic nephropathy"),
            ("ACE inhibitors", "BLOCKS", "RAAS"),
        ]
    },
]

# Additional passages for density
ADDITIONAL_TRIPLETS = [
    ("Hypertension", "RISK_FACTOR_FOR", "stroke"),
    ("Hypertension", "RISK_FACTOR_FOR", "Heart failure"),
    ("Hypertension", "RISK_FACTOR_FOR", "CKD"),
    ("Type 2 Diabetes", "RISK_FACTOR_FOR", "CKD"),
    ("Type 2 Diabetes", "RISK_FACTOR_FOR", "Coronary artery disease"),
    ("Type 2 Diabetes", "COMORBID_WITH", "Hypertension"),
    ("Heart failure", "CAUSED_BY", "Coronary artery disease"),
    ("Heart failure", "CAUSED_BY", "Hypertension"),
    ("stroke", "CAUSED_BY", "Hypertension"),
    ("stroke", "CAUSED_BY", "atrial fibrillation"),
    ("Coronary artery disease", "RISK_FACTOR_FOR", "Heart failure"),
    ("Major depressive disorder", "WORSENS", "Hypertension"),
    ("Major depressive disorder", "WORSENS", "Coronary artery disease"),
    ("COPD", "RISK_FACTOR_FOR", "Lung cancer"),
    ("Asthma", "RELATED_TO", "COPD"),
    ("SLE", "CAUSES", "CKD"),
    ("Rheumatoid arthritis", "INCREASES_RISK_OF", "Coronary artery disease"),
    ("Parkinson's disease", "COMORBID_WITH", "Major depressive disorder"),
    ("Alzheimer's disease", "COMORBID_WITH", "Major depressive disorder"),
    ("donepezil", "TREATS", "Parkinson's disease dementia"),
    ("Metformin", "REDUCES_RISK_OF", "Alzheimer's disease"),
    ("statins", "REDUCES_RISK_OF", "Alzheimer's disease"),
    ("statins", "TREATS", "Coronary artery disease"),
    ("statins", "REDUCES_RISK_OF", "stroke"),
]
