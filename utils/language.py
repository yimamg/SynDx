"""
Language utilities for multi-lingual support
"""

class LanguageUtils:
    """Language support utilities"""
    
    PHRASES = {
        'welcome': {
            'en': 'Welcome',
            'am': 'እንኳን ደህና መጡ',
            'om': 'Baga nagaan dhufte',
            'so': 'Soo dhawoow',
            'ti': 'እንቋዕ ብደሓን መጻእኩም'
        },
        'take_medication': {
            'en': 'Take your medication as prescribed',
            'am': 'መድሀኒትዎን እንደታዘዙት ይውሰዱ',
            'om': 'Qoricha keessan akka ajajametti fudhadhaa',
            'so': 'Daawadaada sida laguu faray qaado',
            'ti': 'መድሀኒትኩም ከምትእዛዝ ሓኪም ውሰዱ'
        },
        'return_if_worsen': {
            'en': 'Return if symptoms worsen',
            'am': 'ምልክቶች ከተባበሩ ይመለሱ',
            'om': 'Yoo mallattoon itti cime deebi\'i',
            'so': 'Hadii calaamaduhu ka sii dareeraan soo noqo',
            'ti': 'ምልክታት እንተበርቲዖም ተመለሱ'
        },
        'partner_treatment': {
            'en': 'Your partner must be treated',
            'am': 'የአጋርዎ ሕክምና አስፈላጊ ነው',
            'om': 'Hiriyaan kee qoricha fudhachuu qaba',
            'so': 'Lamaanahaagu waa inuu daawo qaataa',
            'ti': 'ናይ ብትዊኹም ሕክምና ኣድላዪ እዩ'
        },
        'use_condoms': {
            'en': 'Use condoms',
            'am': 'ኮንዶም ይጠቀሙ',
            'om': 'Kovidoos fayyadami',
            'so': 'Kondhom isticmaal',
            'ti': 'ኮንዶም ተጠቀሙ'
        }
    }
    
    @classmethod
    def translate(cls, phrase_key, language='en'):
        """Translate a phrase to the specified language"""
        phrase_dict = cls.PHRASES.get(phrase_key, {})
        return phrase_dict.get(language, phrase_dict.get('en', phrase_key))
    
    @classmethod
    def get_language_name(cls, code):
        """Get language name from code"""
        names = {
            'en': 'English',
            'am': 'አማርኛ',
            'om': 'Afaan Oromoo',
            'so': 'Soomaali',
            'ti': 'ትግርኛ'
        }
        return names.get(code, code)
