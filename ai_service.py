import openai
import logging
from datetime import datetime

logger = logging.getLogger(__name__)

# Configure your OpenAI API key
OPENAI_API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxx"

def generate_clinical_summary(patient_data, module, diagnosis, findings):
    """Generate AI-powered clinical summary using GPT-3.5 Turbo"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        prompt = f"""As a clinical AI assistant, generate a concise clinical summary for a {module} case:

Patient: {patient_data.get('patient_name', 'Unknown')}
Age: {patient_data.get('age', 'Unknown')}
Module: {module}
Diagnosis: {diagnosis}
Clinical Findings: {findings}

Please provide:
1. A brief clinical assessment
2. Key recommendations based on WHO guidelines
3. Follow-up plan
4. Any red flags to monitor

Format the response as a professional clinical note."""
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a clinical AI assistant helping healthcare workers in primary care settings. Provide concise, evidence-based recommendations."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=300
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        logger.error(f"Error generating AI summary: {e}")
        return f"Based on WHO guidelines for {diagnosis}. Follow standard protocols."

def generate_prescription_ai(case_dict):
    """Generate AI-powered prescription recommendations"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        module = case_dict.get('module_type', '')
        diagnosis = case_dict.get('diagnosis', '')
        triage = case_dict.get('triage', '')
        
        prompt = f"""Based on WHO guidelines, provide treatment recommendations for:

Module: {module}
Diagnosis: {diagnosis}
Triage Level: {triage}

Please provide:
1. First-line treatment
2. Dosage
3. Duration
4. Follow-up interval"""
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a clinical pharmacist providing medication recommendations based on WHO guidelines."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=200
        )
        
        return response.choices[0].message.content
        
    except Exception as e:
        logger.error(f"Error generating prescription AI: {e}")
        return None

def generate_fever_ai_diagnosis(patient_data):
    """Generate AI-powered fever differential diagnosis using GPT-3.5 Turbo"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        # Format data for the prompt
        symptoms_list = patient_data.get('symptoms', [])
        symptoms_text = '\n'.join([f"  • {s}" for s in symptoms_list]) if symptoms_list else "  • None reported"
        
        severe_criteria = patient_data.get('severe_criteria', [])
        severe_text = '\n'.join([f"  • {s}" for s in severe_criteria]) if severe_criteria else "  • None"
        
        risk_factors = patient_data.get('risk_factors', [])
        risk_text = '\n'.join([f"  • {r}" for r in risk_factors]) if risk_factors else "  • None"
        
        # Build comprehensive prompt for differential diagnosis of ALL febrile illnesses
        prompt = f"""You are a clinical infectious disease specialist. Perform a comprehensive differential diagnosis for this febrile patient, considering ALL possible infectious causes.

PATIENT DATA:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Demographics:
  • Age: {patient_data.get('age', 'Unknown')} years
  • Sex: {patient_data.get('sex', 'Unknown')}
  • Pregnant: {patient_data.get('pregnant', 'No')}
  • Weight: {patient_data.get('weight', 'Unknown')} kg

Vital Signs:
  • Temperature: {patient_data.get('temp', 'Unknown')}°C
  • Heart Rate: {patient_data.get('heart_rate', 'Unknown')} bpm
  • Respiratory Rate: {patient_data.get('resp_rate', 'Unknown')}/min

Symptoms:
{symptoms_text}

Severe Criteria (if any):
{severe_text}

Risk Factors:
{risk_text}

Lab Results:
  • Malaria RDT: {patient_data.get('rdt_result', 'Not done')}
  • Malaria Microscopy: {patient_data.get('microscopy', 'Not done')}

Travel/Exposure History: {patient_data.get('travel_history', 'None')}
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Based on this clinical presentation, provide a differential diagnosis with probabilities for the most likely infectious causes.

**IMPORTANT: Consider ALL possible causes of fever, including but not limited to:**
1. Malaria (P. falciparum, P. vivax, P. ovale, P. malariae)
2. Enteric fever (Typhoid, Paratyphoid)
3. Arboviruses (Dengue, Chikungunya, Zika, Yellow fever)
4. Respiratory infections (Influenza, COVID-19, Pneumonia, TB)
5. Bacterial infections (UTI, Pyelonephritis, Meningitis, Sepsis)
6. Rickettsial infections (Typhus, Spotted fever)
7. Leptospirosis
8. Viral hepatitis
9. Other tropical fevers (Brucellosis, Relapsing fever, etc.)

Your response MUST be a valid JSON object with the following structure:
{{
    "primary_diagnosis": "Most likely diagnosis based on evidence",
    "probability": "Estimated probability percentage (e.g., 85%)",
    "clinical_reasoning": "Key evidence supporting the primary diagnosis",
    "differential_diagnosis": [
        {{"condition": "Alternative diagnosis 1", "probability": "percentage", "rationale": "brief reasoning"}},
        {{"condition": "Alternative diagnosis 2", "probability": "percentage", "rationale": "brief reasoning"}},
        {{"condition": "Alternative diagnosis 3", "probability": "percentage", "rationale": "brief reasoning"}}
    ],
    "recommended_tests": ["Test 1", "Test 2", "Test 3"],
    "empiric_treatment": {{
        "drug_name": "Name of medication",
        "dosage": "Dosage with weight-based calculation if applicable",
        "frequency": "How often to take",
        "duration": "How many days",
        "route": "Oral/IV/IM",
        "special_instructions": "Any special instructions (e.g., take with food)"
    }},
    "red_flags": ["Concerning features requiring immediate attention"],
    "referral_needed": true/false
}}

**IMPORTANT: For empiric_treatment, provide a COMPLETE treatment plan with specific drug names, dosages, frequency, duration, and route of administration.**

Return ONLY valid JSON with no additional text."""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a clinical infectious disease specialist. Provide comprehensive differential diagnoses with specific treatment recommendations including drug names, dosages, and duration. Return ONLY valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1200
        )
        
        # Parse the JSON response
        import json
        try:
            result = json.loads(response.choices[0].message.content)
            return result
        except json.JSONDecodeError as e:
            logger.error(f"JSON parse error: {e}")
            return {
                "primary_diagnosis": "Analysis Complete",
                "probability": "N/A",
                "clinical_reasoning": response.choices[0].message.content[:500],
                "differential_diagnosis": [],
                "recommended_tests": ["Complete blood count", "Blood culture", "Malaria test"],
                "empiric_treatment": {
                    "drug_name": "Paracetamol",
                    "dosage": "500mg",
                    "frequency": "Every 6 hours",
                    "duration": "3 days",
                    "route": "Oral",
                    "special_instructions": "Take with food if needed"
                },
                "red_flags": [],
                "referral_needed": False
            }
        
    except Exception as e:
        logger.error(f"Error generating fever AI diagnosis: {e}")
        return {
            "primary_diagnosis": "Unable to generate AI diagnosis",
            "probability": "0%",
            "clinical_reasoning": f"Error: {str(e)}",
            "differential_diagnosis": [],
            "recommended_tests": ["Use WHO syndromic diagnosis", "Follow standard protocols"],
            "empiric_treatment": {
                "drug_name": "Follow clinical guidelines",
                "dosage": "As per protocol",
                "frequency": "As directed",
                "duration": "Based on clinical response",
                "route": "Oral/IV",
                "special_instructions": "Monitor for adverse effects"
            },
            "red_flags": ["Please verify all clinical findings"],
            "referral_needed": False
        }
def generate_respiratory_ai_diagnosis(patient_data):
    """Generate AI-powered respiratory diagnosis using GPT-3.5 Turbo"""
    try:
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        # Format symptoms list
        symptoms_list = patient_data.get('symptoms', [])
        symptoms_text = '\n'.join([f"  • {s}" for s in symptoms_list]) if symptoms_list else "  • None reported"
        
        # Format risk factors
        risk_list = patient_data.get('risk_factors', [])
        risk_text = '\n'.join([f"  • {r}" for r in risk_list]) if risk_list else "  • None"
        
        # Build comprehensive prompt for respiratory differential diagnosis
        prompt = f"""You are a clinical respiratory specialist. Perform a comprehensive differential diagnosis for this patient with respiratory symptoms.

PATIENT DATA:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
Demographics:
  • Age: {patient_data.get('age', 'Unknown')} years ({patient_data.get('age_unit', 'years')})
  • Sex: {patient_data.get('sex', 'Unknown')}
  • Weight: {patient_data.get('weight', 'Unknown')} kg

Vital Signs:
  • Temperature: {patient_data.get('temp', 'Unknown')}°C
  • Respiratory Rate: {patient_data.get('resp_rate', 'Unknown')}/min
  • O2 Saturation: {patient_data.get('spo2', 'Unknown')}%
  • Heart Rate: {patient_data.get('heart_rate', 'Unknown')} bpm

Symptoms:
{symptoms_text}

Clinical Signs:
  • Chest indrawing: {'Yes' if patient_data.get('chest_indrawing') else 'No'}
  • Stridor: {'Yes' if patient_data.get('stridor') else 'No'}
  • Cyanosis: {'Yes' if patient_data.get('cyanosis') else 'No'}
  • Wheeze: {'Yes' if patient_data.get('wheeze') else 'No'}
  • Crackles: {'Yes' if patient_data.get('crackles') else 'No'}

Danger Signs: {'Yes' if patient_data.get('danger_signs') else 'No'}

Risk Factors:
{risk_text}

TB Contact: {'Yes' if patient_data.get('tb_contact') else 'No'}
Cough Duration: {patient_data.get('cough_duration', 'Unknown')} weeks
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Based on this clinical presentation, provide a differential diagnosis with probabilities for the most likely respiratory conditions.

Consider:
- Pneumonia (bacterial vs viral)
- Bronchiolitis (in young children)
- Asthma/Reactive airway disease
- Tuberculosis (especially if cough >2 weeks with risk factors)
- COVID-19
- Influenza
- Pertussis
- Bronchiectasis
- Other respiratory infections

Your response MUST be a valid JSON object with the following structure:
{{
    "primary_diagnosis": "Most likely diagnosis based on evidence",
    "probability": "Estimated probability percentage (e.g., 85%)",
    "clinical_reasoning": "Key evidence supporting the primary diagnosis",
    "differential_diagnosis": [
        {{"condition": "Alternative diagnosis 1", "probability": "percentage", "rationale": "brief reasoning"}},
        {{"condition": "Alternative diagnosis 2", "probability": "percentage", "rationale": "brief reasoning"}},
        {{"condition": "Alternative diagnosis 3", "probability": "percentage", "rationale": "brief reasoning"}}
    ],
    "recommended_tests": ["Test 1", "Test 2", "Test 3"],
    "empiric_treatment": {{
        "drug_name": "Name of medication",
        "dosage": "Dosage with weight-based calculation if applicable",
        "frequency": "How often to take",
        "duration": "How many days",
        "route": "Oral/IV/Inhaled",
        "special_instructions": "Any special instructions"
    }},
    "red_flags": ["Concerning features requiring immediate attention"],
    "referral_needed": true/false
}}

Return ONLY valid JSON with no additional text."""

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a clinical respiratory specialist. Provide evidence-based differential diagnoses with specific treatment recommendations. Return ONLY valid JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.3,
            max_tokens=1200
        )
        
        import json
        try:
            result = json.loads(response.choices[0].message.content)
            return result
        except json.JSONDecodeError as e:
            logger.error(f"JSON parse error: {e}")
            return {
                "primary_diagnosis": "Analysis Complete",
                "probability": "N/A",
                "clinical_reasoning": response.choices[0].message.content[:500],
                "differential_diagnosis": [],
                "recommended_tests": ["Chest X-ray", "Complete blood count", "Oxygen saturation monitoring"],
                "empiric_treatment": {
                    "drug_name": "Follow clinical guidelines",
                    "dosage": "Based on clinical assessment",
                    "frequency": "As directed",
                    "duration": "Based on response",
                    "route": "Oral/IV",
                    "special_instructions": "Monitor for deterioration"
                },
                "red_flags": [],
                "referral_needed": False
            }
        
    except Exception as e:
        logger.error(f"Error generating respiratory AI diagnosis: {e}")
        return {
            "primary_diagnosis": "Unable to generate AI diagnosis",
            "probability": "0%",
            "clinical_reasoning": f"Error: {str(e)}",
            "differential_diagnosis": [],
            "recommended_tests": ["Use WHO IMCI guidelines", "Follow standard protocols"],
            "empiric_treatment": {
                "drug_name": "Follow clinical guidelines",
                "dosage": "Based on WHO IMCI",
                "frequency": "As directed",
                "duration": "Based on classification",
                "route": "Oral/IV",
                "special_instructions": "Monitor for deterioration"
            },
            "red_flags": ["Please verify all clinical findings"],
            "referral_needed": False
        }
        
