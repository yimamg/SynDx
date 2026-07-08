import logging
import requests
from datetime import datetime

logger = logging.getLogger(__name__)

# Prevention messages in Amharic
PREVENTION_MESSAGES = {
    'malaria': {
        'amharic': 'ወባ መከላከል፦ በወባ ትንኝ መደፈሪያ አልጋ ላይ ይተኛሉ፣ ቤትዎን በመስኮት ይክፈቱ፣ የረጅም ልብስ ይልበሱ።',
        'english': 'Malaria prevention: Sleep under insecticide-treated nets, keep windows open, wear long sleeves.'
    },
    'diarrhea': {
        'amharic': 'ተቅማጥ መከላከል፦ እጅዎን በሳሙና በደንብ ይታጠቡ፣ የበሰለ ምግብ ብቻ ይብሉ፣ የተቀቀለ ውሃ ይጠጡ።',
        'english': 'Diarrhea prevention: Wash hands thoroughly with soap, eat only cooked food, drink boiled water.'
    },
    'respiratory': {
        'amharic': 'የመተንፈሻ አካል በሽታ መከላከል፦ በሚያስነጥሱ ጊዜ አፍዎን ይሸፍኑ፣ አየር በሚዘዋወርበት ቦታ ይኑሩ፣ ማኅበራዊ ርቀት ይጠብቁ።',
        'english': 'Respiratory prevention: Cover mouth when coughing, stay in ventilated areas, maintain social distance.'
    },
    'sti': {
        'amharic': 'የግብረ ሥጋ በሽታ መከላከል፦ ኮንዶም ይጠቀሙ፣ ታማኝ አጋር ይኑርዎት፣ መደበኛ ምርመራ ያድርጉ።',
        'english': 'STI prevention: Use condoms, have faithful partner, get regular testing.'
    },
    'maternal': {
        'amharic': 'የእናቶች ጤና መከላከል፦ የቅድመ ወሊድ ክትትል ይከታተሉ፣ የተመጣጠነ ምግብ ይመገቡ፣ ብረት እና ፎሊክ አሲድ ይውሰዱ።',
        'english': 'Maternal prevention: Attend antenatal care, eat balanced diet, take iron and folic acid.'
    },
    'ncd': {
        'amharic': 'ሥር የሰደደ በሽታ መከላከል፦ ጤናማ ምግብ ይመገቡ፣ አዘውትረው የአካል ብቃት እንቅስቃሴ ያድርጉ፣ ጨው እና ስኳር ይቀንሱ።',
        'english': 'NCD prevention: Eat healthy food, exercise regularly, reduce salt and sugar.'
    }
}

def send_sms(phone_number, message):
    """Send SMS using Africa's Talking or Twilio"""
    # This is a placeholder - configure your SMS provider
    
    logger.info(f"SMS to {phone_number}: {message}")
    
    # Example for Africa's Talking (uncomment and configure)
    """
    import africastalking
    africastalking.initialize(username='YOUR_USERNAME', api_key='YOUR_API_KEY')
    sms = africastalking.SMS
    response = sms.send(message, [phone_number])
    return response
    """
    
    # Example for Twilio (uncomment and configure)
    """
    from twilio.rest import Client
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body=message,
        from_='+1234567890',
        to=phone_number
    )
    """
    
    return {'status': 'simulated', 'to': phone_number, 'message': message}

def get_prevention_message(module, diagnosis, phone_number, patient_name=''):
    """Generate and send prevention message based on diagnosis"""
    
    # Map diagnosis to message category
    category = None
    diagnosis_upper = diagnosis.upper() if diagnosis else ''
    
    if module == 'fever' and 'MALARIA' in diagnosis_upper:
        category = 'malaria'
    elif module == 'diarrhea':
        category = 'diarrhea'
    elif module == 'respiratory':
        category = 'respiratory'
    elif module == 'sti':
        category = 'sti'
    elif module == 'maternal':
        category = 'maternal'
    elif module == 'ncd':
        category = 'ncd'
    
    if category and phone_number and phone_number != '':
        message = PREVENTION_MESSAGES[category]['amharic']
        # Add patient name if provided
        if patient_name:
            full_message = f"ሰላም {patient_name}! {message} እባክዎ ራስዎን ይጠብቁ። ከሲንዲክስ ጤና ቡድን"
        else:
            full_message = f"ሰላም! {message} እባክዎ ራስዎን ይጠብቁ። ከሲንዲክስ ጤና ቡድን"
        
        return send_sms(phone_number, full_message)
    
    return None

def send_prescription_sms(phone_number, patient_name, diagnosis, treatment):
    """Send prescription summary via SMS"""
    if phone_number and phone_number != '':
        message = f"ሰላም {patient_name}! ምርመራ: {diagnosis}. ህክምና: {treatment}. እባክዎ መድሀኒትዎን በጊዜ ይውሰዱ። ከሲንዲክስ ጤና ቡድን"
        return send_sms(phone_number, message)
    return None
