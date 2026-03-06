from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity, get_jwt
from models.user import User, db
from models.health_data import IoTReading, TriageResult
from offline.sync_handler import sync_handler_instance
from utils.jwt_helpers import get_user_id, get_user_role, get_user_region

chw_bp = Blueprint('chw', __name__)

@chw_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def chw_dashboard():
    """Retrieve CHW status, including assigned region and recent activity"""
    role = get_user_role()
    if role != 'chw':
        return jsonify({"msg": "Access Denied"}), 403
        
    chw_id = get_user_id()
    region = get_user_region()
    
    # List of patients in CHW region
    patients = User.query.filter_by(role='patient', region=region).all()
    
    # Recent IoT measurements captured by CHW
    recent_readings = IoTReading.query.filter_by(chw_id=chw_id).order_by(IoTReading.timestamp.desc()).limit(10).all()
    
    return jsonify({
        "assigned_patients": [
            {
                "id": p.id, "name": p.full_name, "phone": p.phone, "location": p.location
            } for p in patients
        ],
        "recent_readings": [
            {
                "id": r.id, "patient_id": r.patient_id, "type": r.reading_type, "value": r.value,
                "unit": r.unit, "time": r.timestamp.strftime("%Y-%m-%d %H:%M")
            } for r in recent_readings
        ]
    })

@chw_bp.route('/sync', methods=['POST'])
@jwt_required()
def chw_sync_data():
    """Process bulk sync from CHW's offline device"""
    data = request.get_json()
    result = sync_handler_instance.handle_bulk_sync(data)
    return jsonify(result), 200

@chw_bp.route('/register-patient', methods=['POST'])
@jwt_required()
def chw_register_patient():
    """Register a new patient from the field"""
    role = get_user_role()
    if role != 'chw':
        return jsonify({"msg": "Access Denied"}), 403
        
    region = get_user_region()
        
    data = request.get_json()
    
    # Check if patient already exists
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"msg": "Email already exists"}), 400
    if User.query.filter_by(phone=data['phone']).first():
        return jsonify({"msg": "Phone already exists"}), 400

    new_patient = User(
        full_name=data['full_name'],
        email=data['email'],
        phone=data['phone'],
        role='patient',
        location=data.get('location'),
        medical_history=data.get('medical_history'),
        chronic_conditions=data.get('chronic_conditions'),
        emergency_contact=data.get('emergency_contact'),
        region=region # Assign to the CHW's region
    )
    new_patient.set_password(data.get('password', 'password123'))
    
    db.session.add(new_patient)
    db.session.commit()
    
    return jsonify({"msg": "Patient registered successfully", "id": new_patient.id}), 201

@chw_bp.route('/reading', methods=['POST'])
@jwt_required()
def add_iot_reading():
    """Manually add an IoT device reading for a patient"""
    data = request.get_json()
    chw_id = get_user_id()
    
    new_reading = IoTReading(
        patient_id=data.get('patient_id'),
        chw_id=chw_id,
        reading_type=data['type'],
        value=data['value'],
        unit=data['unit'],
        device_id=data.get('device_id')
    )
    
    db.session.add(new_reading)
    db.session.commit()
    return jsonify({"msg": "Reading added successfully"}), 201
