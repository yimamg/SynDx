"""
AI-powered STI diagnosis service
"""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class AIDiagnosisService:
    """AI-powered STI diagnosis and commentary"""
    
    def __init__(self, api_key=None):
        self.api_key = api_key
        self.use_mock = True  # Always use mock for now
        
    def generate_commentary(self, patient_data, who_diagnosis):
        """Generate mock AI commentary"""
        symptoms = patient_data.get('symptoms', [])
        
        commentary = f"""
Based on the presented symptoms, this case aligns with **{who_diagnosis.get('name', 'STI syndrome')}**.

**Clinical Reasoning:**
- Primary symptoms: {', '.join(symptoms[:3]) if symptoms else 'None specified'}

**Key Considerations:**
1. Follow WHO 2016 syndromic management guidelines
2. Partner notification and treatment is essential
3. HIV and syphilis co-testing recommended

*This is clinical decision support only.*
"""
        return {
            'success': True,
            'commentary': commentary,
            'provider': 'Clinical Guidelines',
            'confidence': 75
        }
    
    def generate_patient_education(self, diagnosis, language='english'):
        """Generate patient education materials"""
        return {
            'treatment': f"Treatment: {diagnosis.get('treatment', {}).get('first_line', {}).get('regimen', 'Take all medications as prescribed')}",
            'adherence': "Take ALL medications as prescribed",
            'partner': "Your partner(s) MUST also be treated",
            'abstinence': "Avoid sex until treatment is complete",
            'follow_up': f"Follow up: {diagnosis.get('follow_up', 'Return if symptoms persist')}",
            'prevention': "Use condoms consistently"
        }
    
    def generate_sms(self, diagnosis, language='english', phone=None):
        """Generate SMS message"""
        edu = self.generate_patient_education(diagnosis, language)
        
        sms = f"{edu['treatment']} {edu['adherence']} {edu['partner']} {edu['follow_up']}"
        
        if len(sms) > 160:
            sms = sms[:157] + "..."
        
        if phone:
            return f"To {phone}: {sms}"
        return sms
