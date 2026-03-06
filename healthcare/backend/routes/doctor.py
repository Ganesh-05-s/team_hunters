from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from utils.jwt_helpers import get_user_id, get_user_role
from models.user import User, db
from models.consultation import Appointment, ConsultationRecord
from models.prescription import Prescription

doctor_bp = Blueprint('doctor', __name__)

@doctor_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def doctor_dashboard():
    """Retrieve all data needed for the doctor dashboard"""
    role = get_user_role()
    if role != 'doctor':
        return jsonify({"msg": "Access Denied"}), 403
        
    doctor_id = get_user_id()
    
    # Show doctor their queue of pending and confirmed appointments
    appointments = Appointment.query.filter_by(doctor_id=doctor_id).filter(
        Appointment.status.in_(['pending', 'confirmed'])
    ).order_by(Appointment.scheduled_time.asc()).all()
    
    # Past consultation history
    past_consultations = Appointment.query.filter_by(doctor_id=doctor_id).filter(
        Appointment.status == 'completed'
    ).order_by(Appointment.scheduled_time.desc()).limit(10).all()
    
    return jsonify({
        "appointment_queue": [
            {
                "id": a.id, "patient_id": a.patient_id, "patient_name": User.query.get(a.patient_id).full_name,
                "time": a.scheduled_time.strftime("%Y-%m-%d %H:%M"), 
                "status": a.status, "symptoms": a.symptoms
            } for a in appointments
        ],
        "past_consultations": [
            {
                "id": a.id, "patient_name": User.query.get(a.patient_id).full_name,
                "time": a.scheduled_time.strftime("%Y-%m-%d %H:%M"), 
                "status": a.status
            } for a in past_consultations
        ]
    })

@doctor_bp.route('/patient-records/<int:patient_id>', methods=['GET'])
@jwt_required()
def get_patient_records(patient_id):
    """Retrieve a patient's historical medical records"""
    patient = User.query.get_or_404(patient_id)
    history = ConsultationRecord.query.join(Appointment).filter(
        Appointment.patient_id == patient_id
    ).order_by(ConsultationRecord.created_at.desc()).all()
    
    return jsonify({
        "patient_name": patient.full_name,
        "phone": patient.phone,
        "medical_history": patient.medical_history,
        "chronic_conditions": patient.chronic_conditions,
        "history": [
            {
                "id": r.id, 
                "date": r.created_at.strftime("%Y-%m-%d"), 
                "diagnosis": r.diagnosis, 
                "notes": r.doctor_notes
            } for r in history
        ]
    })
