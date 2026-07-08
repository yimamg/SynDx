"""
Universal save function for all modules
Call this from each module's JavaScript
"""

import sqlite3
import json
from datetime import datetime

class DataSaver:
    def __init__(self, db_path='/home/yimam/SynDx/clinic.db'):
        self.db_path = db_path
    
    def save_screening(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO screenings (
                patient_id, patient_name, age, sex, pregnant,
                temp, heart_rate, resp_rate, bp,
                danger_signs, risk_factors, chief_complaint,
                triage, triage_score, recommended_module,
                screening_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('sex'),
            data.get('pregnant', 'No'),
            data.get('temp'),
            data.get('heart_rate'),
            data.get('resp_rate'),
            data.get('bp'),
            ','.join(data.get('danger_signs', [])),
            ','.join(data.get('risk_factors', [])),
            data.get('chief_complaint'),
            data.get('triage'),
            data.get('triage_score'),
            data.get('recommended_module'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_respiratory(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO respiratory_assessments (
                patient_id, patient_name, age, age_unit,
                resp_rate, spo2, temp,
                chest_indrawing, stridor, cyanosis,
                classification, tb_suspect,
                triage, triage_score,
                assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('age_unit', 'years'),
            data.get('resp_rate'),
            data.get('spo2'),
            data.get('temp'),
            1 if data.get('chest_indrawing') else 0,
            1 if data.get('stridor') else 0,
            1 if data.get('cyanosis') else 0,
            data.get('classification'),
            1 if data.get('tb_suspect') else 0,
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_fever(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO fever_assessments (
                patient_id, patient_name, age, temp,
                rdt_result, diagnosis, severe_malaria,
                triage, triage_score,
                assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('temp'),
            data.get('rdt_result', 'not_done'),
            data.get('diagnosis'),
            1 if data.get('severe_malaria') else 0,
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_sti(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO sti_assessments (
                patient_id, patient_name, age, sex,
                pregnant, hiv, symptoms,
                risk_factors, syndrome, pathogens,
                treatment, labs, follow_up,
                partner_message, triage, triage_score,
                assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('sex'),
            data.get('pregnant', 'No'),
            data.get('hiv', 'Unknown'),
            ','.join(data.get('symptoms', [])),
            ','.join(data.get('risk_factors', [])),
            data.get('syndrome'),
            data.get('pathogens'),
            data.get('treatment'),
            data.get('labs'),
            data.get('follow_up'),
            data.get('partner_message'),
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_maternal(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO maternal_assessments (
                patient_id, patient_name, age, gravida, parity,
                gestational_age, systolic, diastolic, temp,
                heart_rate, hb, urine_protein,
                red_dangers, yellow_warnings, risk_factors,
                preeclampsia, risk_level, actions, referral,
                triage, triage_score, assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('gravida', 1),
            data.get('parity', 0),
            data.get('gestational_age'),
            data.get('systolic'),
            data.get('diastolic'),
            data.get('temp'),
            data.get('heart_rate'),
            data.get('hb'),
            data.get('urine_protein', 'negative'),
            ','.join(data.get('red_dangers', [])),
            ','.join(data.get('yellow_warnings', [])),
            ','.join(data.get('risk_factors', [])),
            1 if data.get('preeclampsia') else 0,
            data.get('risk_level'),
            data.get('actions'),
            data.get('referral'),
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_diarrhea(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO diarrhea_assessments (
                patient_id, patient_name, age, age_unit,
                weight, temp, condition,
                sunken_eyes, thirst, drinks_poorly,
                skin_pinch_slow, skin_pinch_very, blood_in_stool,
                stool_freq, vomiting, urine_output,
                classification, plan, ors_amount, referral,
                triage, triage_score, assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('age_unit', 'years'),
            data.get('weight'),
            data.get('temp'),
            data.get('condition', 'well'),
            1 if data.get('sunken_eyes') else 0,
            1 if data.get('thirst') else 0,
            1 if data.get('drinks_poorly') else 0,
            1 if data.get('skin_pinch_slow') else 0,
            1 if data.get('skin_pinch_very') else 0,
            1 if data.get('blood_in_stool') else 0,
            data.get('stool_freq', 0),
            data.get('vomiting', 0),
            data.get('urine_output', 'normal'),
            data.get('classification'),
            data.get('plan'),
            data.get('ors_amount', 0),
            data.get('referral'),
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
    
    def save_ncd(self, data):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO ncd_assessments (
                patient_id, patient_name, age, sex,
                systolic, diastolic, glucose,
                cholesterol, hdl, weight, height, waist,
                bmi, bmi_category, bp_category, glucose_category,
                cvd_risk, risk_category,
                lifestyle, medications, follow_up,
                triage, triage_score, assessment_date
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data.get('patient_id', f"PT{datetime.now().strftime('%Y%m%d%H%M%S')}"),
            data.get('patient_name', 'Anonymous'),
            data.get('age'),
            data.get('sex'),
            data.get('systolic'),
            data.get('diastolic'),
            data.get('glucose'),
            data.get('cholesterol'),
            data.get('hdl'),
            data.get('weight'),
            data.get('height'),
            data.get('waist'),
            data.get('bmi'),
            data.get('bmi_category'),
            data.get('bp_category'),
            data.get('glucose_category'),
            data.get('cvd_risk', 0),
            data.get('risk_category'),
            data.get('lifestyle'),
            data.get('medications'),
            data.get('follow_up'),
            data.get('triage'),
            data.get('triage_score'),
            datetime.now().isoformat()
        ))
        
        conn.commit()
        conn.close()
        return cursor.lastrowid
