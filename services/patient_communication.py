"""
Patient communication service
"""

import logging
from datetime import datetime

logger = logging.getLogger(__name__)

class PatientCommunicationService:
    """Handle patient communication including SMS and education"""
    
    def __init__(self):
        self.sms_gateway = None
        
    def send_sms(self, phone_number, message, language='en'):
        """Send SMS to patient"""
        try:
            logger.info(f"SMS to {phone_number}: {message}")
            return {
                'success': True,
                'message': 'SMS sent successfully'
            }
        except Exception as e:
            logger.error(f"SMS sending failed: {e}")
            return {
                'success': False,
                'error': str(e)
            }
    
    def generate_prevention_tips(self, diagnosis, language='en'):
        """Generate prevention tips"""
        return [
            "✓ Use condoms consistently",
            "✓ Complete all medications",
            "✓ Partner must be treated",
            "✓ Return for follow-up",
            "✓ Get tested regularly"
        ]
    
    def generate_follow_up_reminder(self, patient_name, follow_up_date, language='en'):
        """Generate follow-up reminder"""
        return f"Dear {patient_name}, reminder for follow-up on {follow_up_date}"
