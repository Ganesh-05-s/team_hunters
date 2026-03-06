from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User, db
from models.consultation import Appointment, ConsultationRecord
from models.prescription import Prescription
from models.health_data import TriageResult
from utils.jwt_helpers import get_user_id

patient_bp = Blueprint('patient', __name__)

@patient_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def patient_dashboard():
    user_id = get_user_id()
    appointments = Appointment.query.filter_by(patient_id=user_id).order_by(Appointment.scheduled_time.desc()).all()
    triage_history = TriageResult.query.filter_by(patient_id=user_id).order_by(TriageResult.created_at.desc()).all()
    prescriptions = Prescription.query.filter_by(patient_id=user_id).order_by(Prescription.created_at.desc()).all()
    
    return jsonify({
        "appointments": [
            {
                "id": a.id, "time": a.scheduled_time.strftime("%Y-%m-%d %H:%M"), 
                "status": a.status, "symptoms": a.symptoms
            } for a in appointments
        ],
        "triage_results": [
            {
                "id": t.id, "symptoms": t.symptoms, "severity": t.severity, 
                "recommendation": t.recommendation, "time": t.created_at.strftime("%Y-%m-%d")
            } for t in triage_history
        ],
        "prescriptions": [
            {
                "id": p.id, "medications": p.medication_list, "dosage": p.dosage_instructions,
                "date": p.created_at.strftime("%Y-%m-%d"), "image_url": p.prescription_image
            } for p in prescriptions
        ]
    })
