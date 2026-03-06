from models.user import db
from datetime import datetime

class IoTReading(db.Model):
    __tablename__ = 'iot_readings'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=True) # Optional for anonymized data
    chw_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False) # CHW who took the reading
    reading_type = db.Column(db.String(50), nullable=False) # 'SPO2', 'HR', 'Temp', 'BP', etc.
    value = db.Column(db.Float, nullable=False)
    unit = db.Column(db.String(20), nullable=True) # '%', 'bpm', 'degC', 'mmHg', etc.
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    device_id = db.Column(db.String(100), nullable=True) # IoT device identifier

class TriageResult(db.Model):
    __tablename__ = 'triage_results'
    id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    symptoms = db.Column(db.Text, nullable=False)
    severity = db.Column(db.String(20), nullable=False) # 'Mild', 'Moderate', 'Emergency'
    recommendation = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
