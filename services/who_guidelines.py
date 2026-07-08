"""
WHO 2016 STI Syndromic Management Guidelines
"""

class WHOGuidelines:
    """WHO 2016 STI Syndromic Management Guidelines"""
    
    SYNDROMES = {
        'urethral_discharge': {
            'name': 'Urethral Discharge Syndrome',
            'icd10': 'N34.1',
            'sex': ['Male'],
            'symptoms': ['Urethral discharge', 'Dysuria'],
            'pathogens': ['Neisseria gonorrhoeae', 'Chlamydia trachomatis'],
            'treatment': {
                'first_line': {
                    'regimen': 'Ceftriaxone 500mg IM single dose + Doxycycline 100mg PO bid x7d',
                }
            },
            'labs': ['Gram stain', 'NAAT for GC/CT'],
            'follow_up': 'Reassess in 7 days'
        },
        'vaginal_discharge': {
            'name': 'Vaginal Discharge Syndrome',
            'icd10': 'N76.0',
            'sex': ['Female'],
            'symptoms': ['Vaginal discharge', 'Itching/burning'],
            'pathogens': ['N. gonorrhoeae', 'C. trachomatis', 'Trichomonas vaginalis'],
            'treatment': {
                'first_line': {
                    'regimen': 'Ceftriaxone 500mg IM single dose + Doxycycline 100mg PO bid x7d + Metronidazole 500mg PO bid x7d',
                }
            },
            'labs': ['Wet mount', 'NAAT'],
            'follow_up': 'Reassess in 7-14 days'
        },
        'pid': {
            'name': 'Pelvic Inflammatory Disease',
            'icd10': 'N73.9',
            'sex': ['Female'],
            'symptoms': ['Lower abdominal pain', 'Fever', 'Vaginal discharge'],
            'pathogens': ['N. gonorrhoeae', 'C. trachomatis', 'Anaerobes'],
            'treatment': {
                'first_line': {
                    'regimen': 'Ceftriaxone 500mg IM single dose + Doxycycline 100mg PO bid x14d + Metronidazole 500mg PO bid x14d',
                }
            },
            'labs': ['Pregnancy test', 'Ultrasound'],
            'follow_up': 'Reassess in 3 days'
        },
        'genital_ulcer': {
            'name': 'Genital Ulcer Disease',
            'icd10': 'A57',
            'sex': ['Male', 'Female'],
            'symptoms': ['Genital ulcer(s)'],
            'pathogens': ['Treponema pallidum', 'HSV'],
            'treatment': {
                'first_line': {
                    'regimen': 'Benzathine Penicillin G 2.4 million IU IM single dose + Acyclovir 400mg PO tid x7d',
                }
            },
            'labs': ['RPR/VDRL', 'HSV PCR'],
            'follow_up': 'RPR titers at 1,3,6,12 months'
        }
    }
    
    @classmethod
    def get_diagnosis(cls, sex, symptoms, pregnant=False, hiv_status='Unknown'):
        """Get WHO syndromic diagnosis based on symptoms"""
        symptom_set = set(symptoms)
        
        # Check each syndrome
        for syndrome_id, syndrome in cls.SYNDROMES.items():
            if sex not in syndrome['sex']:
                continue
            if any(symptom in symptom_set for symptom in syndrome['symptoms']):
                result = syndrome.copy()
                result['id'] = syndrome_id
                return result
        
        # Default return
        return {
            'id': 'unknown',
            'name': 'Undifferentiated Syndrome',
            'icd10': 'R69',
            'pathogens': ['Unknown'],
            'treatment': {'first_line': {'regimen': 'Symptomatic care'}},
            'labs': ['HIV/syphilis screening'],
            'follow_up': 'Reassess in 3-5 days'
        }
