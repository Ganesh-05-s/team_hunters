from models.user import db
from datetime import datetime

class Prescription(db.Model):
    __tablename__ = 'prescriptions'
    id = db.Column(db.Integer, primary_key=True)
    consultation_id = db.Column(db.Integer, db.ForeignKey('consultation_records.id'), nullable=False)
    patient_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    doctor_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    medication_list = db.Column(db.Text, nullable=False) # JSON or markdown list of medications
    dosage_instructions = db.Column(db.Text, nullable=False)
    prescription_image = db.Column(db.String(255), nullable=True) # Path to uploaded handwritten prescription image
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
