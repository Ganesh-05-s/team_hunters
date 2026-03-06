from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from models.user import User, db
from models.consultation import Appointment, ConsultationRecord
from models.prescription import Prescription
from datetime import datetime
from utils.jwt_helpers import get_user_id, get_user_role
from utils.jwt_helpers import get_user_id, get_user_role

consultation_bp = Blueprint('consultation', __name__)

@consultation_bp.route('/book', methods=['POST'])
@jwt_required()
def book_appointment():
    """Book a new healthcare appointment for a patient"""
    user_id = get_user_id()
    
    new_appointment = Appointment(
        patient_id=user_id,
        doctor_id=int(data.get('doctor_id')),
        scheduled_time=datetime.fromisoformat(data['time']),
        symptoms=data.get('symptoms'),
        status='pending'
    )
    
    db.session.add(new_appointment)
    db.session.commit()
    return jsonify({"msg": "Appointment booked", "id": new_appointment.id}), 201

@consultation_bp.route('/history', methods=['GET'])
@jwt_required()
def consultation_history():
    """Download historical consultation records for the current user"""
    user_id = get_user_id()
    role = get_user_role()
    
    # Query logic based on role: patients see their own, doctors see those they conducted
    if role == 'patient':
        records = Appointment.query.filter_by(patient_id=user_id).order_by(Appointment.scheduled_time.desc()).all()
    else:
        records = Appointment.query.filter_by(doctor_id=user_id).order_by(Appointment.scheduled_time.desc()).all()
        
    return jsonify({
        "records": [
            {
                "id": r.id, 
                "doctor_name": User.query.get(r.doctor_id).full_name if r.doctor_id else "Unassigned",
                "time": r.scheduled_time.strftime("%Y-%m-%d %H:%M"), 
                "status": r.status,
                "symptoms": r.symptoms
            } for r in records
        ]
    })

@consultation_bp.route('/complete/<int:appointment_id>', methods=['POST'])
@jwt_required()
def complete_consultation(appointment_id):
    """Marks an appointment as completed and logs the medical encounter"""
    data = request.get_json()
    role = get_user_role()
    if role != 'doctor':
        return jsonify({"msg": "Only doctors can complete consultations"}), 403
        
    appointment = Appointment.query.get_or_404(appointment_id)
    appointment.status = 'completed'
    
    record = ConsultationRecord(
        appointment_id=appointment_id,
        doctor_notes=data.get('notes'),
        diagnosis=data.get('diagnosis')
    )
    
    db.session.add(record)
    db.session.commit()
    return jsonify({"msg": "Consultation finalized", "id": record.id}), 200

@consultation_bp.route('/prescription', methods=['POST'])
@jwt_required()
def create_prescription():
    """Stores a digital prescription for a patient"""
    data = request.get_json()
    new_p = Prescription(
        consultation_id=data['consultation_id'],
        patient_id=data['patient_id'],
        doctor_id=get_user_id(),
        medication_list=data['medication_list'],
        dosage_instructions=data['dosage_instructions']
    )
    db.session.add(new_p)
    db.session.commit()
    return jsonify({"msg": "Prescription created"}), 201
