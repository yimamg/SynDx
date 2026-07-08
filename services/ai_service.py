"""
AI-powered STI diagnosis service
"""

import logging
import os
import json
from datetime import datetime

logger = logging.getLogger(__name__)

class AIDiagnosisService:
    """AI service for STI diagnosis using GPT"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get('OPENAI_API_KEY')
        self.use_mock = not self.api_key
        logger.info(f"AI Service initialized. Using mock: {self.use_mock}")
    
    def diagnose(self, patient_data):
        """Get AI diagnosis based on patient data"""
        if self.use_mock:
            return self._mock_diagnosis(patient_data)
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=self.api_key)
            
            prompt = self._build_prompt(patient_data)
            
            response = client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert in STI diagnosis following WHO 2016 guidelines. Provide detailed clinical assessments."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.3,
                max_tokens=800
            )
            
            return {
                'success': True,
                'diagnosis': response.choices[0].message.content,
                'provider': 'OpenAI GPT-3.5',
                'confidence': 'high'
            }
            
        except Exception as e:
            logger.error(f"AI service error: {e}")
            return self._mock_diagnosis(patient_data)
    
    def _mock_diagnosis(self, patient_data):
        """Mock AI diagnosis for testing"""
        symptoms = patient_data.get('symptoms', [])
        sex = patient_data.get('sex', 'Unknown')
        
        if 'urethral discharge' in str(symptoms).lower() and sex == 'Male':
            diagnosis = """
Based on the presented symptoms, this appears to be **Urethral Discharge Syndrome**.

**Clinical Assessment:**
- Most likely pathogens: Neisseria gonorrhoeae or Chlamydia trachomatis
- Recommended treatment: Ceftriaxone 500mg IM + Doxycycline 100mg PO bid x7d
- Consider NAAT testing for confirmation

**Key Considerations:**
- Partner notification and treatment essential
- HIV and syphilis co-testing recommended
- Return in 7 days for test of cure
"""
        elif 'vaginal discharge' in str(symptoms).lower() and sex == 'Female':
            diagnosis = """
Based on the presented symptoms, this appears to be **Vaginal Discharge Syndrome**.

**Clinical Assessment:**
- Possible pathogens: N. gonorrhoeae, C. trachomatis, T. vaginalis, or BV
- Recommended treatment: Ceftriaxone 500mg IM + Doxycycline 100mg bid x7d + Metronidazole 500mg bid x7d
- Consider wet mount microscopy

**Key Considerations:**
- Complete all medications even if symptoms improve
- Partner treatment required
- Return if symptoms persist after 7 days
"""
        else:
            diagnosis = """
Based on the presented symptoms, this appears to be an **STI Syndrome**.

**Clinical Assessment:**
- Differential diagnoses include various STI pathogens
- Recommended approach: Follow WHO syndromic management guidelines
- Consider comprehensive STI screening

**Key Considerations:**
- Practice safe sex
- Partner notification advised
- Return for follow-up in 7 days
"""
        
        return {
            'success': True,
            'diagnosis': diagnosis,
            'provider': 'Mock AI Service',
            'confidence': 'medium'
        }
    
    def _build_prompt(self, patient_data):
        """Build prompt for AI"""
        symptoms = patient_data.get('symptoms', [])
        risks = patient_data.get('risks', [])
        
        prompt = f"""
Patient Information:
- Age: {patient_data.get('age', 'Unknown')}
- Sex: {patient_data.get('sex', 'Unknown')}
- Pregnant: {patient_data.get('pregnant', 'No')}
- HIV Status: {patient_data.get('hiv', 'Unknown')}
- Temperature: {patient_data.get('temperature', 'Normal')}
- Pain Level: {patient_data.get('pain', '0')}/10

Symptoms:
{chr(10).join(['- ' + s for s in symptoms]) if symptoms else '- None reported'}

Risk Factors:
{chr(10).join(['- ' + r for r in risks]) if risks else '- None reported'}

Please provide a comprehensive STI diagnosis including:
1. Primary diagnosis
2. Differential diagnoses
3. Recommended treatment
4. Laboratory tests needed
5. Patient counseling points
6. Follow-up plan
"""
        return prompt
