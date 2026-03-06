from flask import Blueprint, jsonify, request
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity, get_jwt
from datetime import datetime, timedelta
import random
from models.user import User, db
from utils.jwt_helpers import get_user_id

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register a new user"""
    data = request.get_json()
    if User.query.filter_by(email=data['email']).first():
        return jsonify({"msg": "Email already registered"}), 400
    
    if User.query.filter_by(phone=data['phone']).first():
        return jsonify({"msg": "Phone number already in use"}), 400
    
    new_user = User(
        email=data['email'],
        phone=data['phone'],
        role=data.get('role', 'patient'),
        full_name=data['full_name'],
        location=data.get('location')
    )
    if 'password' in data:
        new_user.set_password(data['password'])
    else:
        return jsonify({"msg": "Password is required"}), 400
        
    db.session.add(new_user)
    db.session.commit()
    return jsonify({"msg": "Registration successful"}), 201

@auth_bp.route('/login', methods=['POST'])
def login():
    """Login based on Email and Password"""
    data = request.get_json()
    email = data.get('email')
    password = data.get('password')
    
    if not email or not password:
        return jsonify({"msg": "Email and password are required"}), 400
        
    user = User.query.filter_by(email=email).first()
    
    if not user:
        return jsonify({"msg": "User not found"}), 404
        
    if not user.check_password(password):
        return jsonify({"msg": "Invalid password"}), 401
    
    access_token = create_access_token(
        identity=str(user.id), 
        additional_claims={"role": user.role, "region": user.region}
    )
    return jsonify({
        "access_token": access_token, 
        "user": {
            "id": user.id,
            "role": user.role,
            "full_name": user.full_name,
            "email": user.email,
            "phone": user.phone,
            "location": user.location,
            "medical_history": user.medical_history,
            "chronic_conditions": user.chronic_conditions,
            "emergency_contact": user.emergency_contact,
            "qualification": user.qualification,
            "region": user.region,
            "availability": user.availability
        }
    }), 200

@auth_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_profile():
    """Get current user's profile"""
    user_id = get_user_id()
    user = User.query.get(user_id)
    if not user:
        return jsonify({"msg": "User not found"}), 404
    
    return jsonify({
        "full_name": user.full_name,
        "email": user.email,
        "phone": user.phone,
        "role": user.role,
        "location": user.location,
        "medical_history": user.medical_history,
        "chronic_conditions": user.chronic_conditions,
        "emergency_contact": user.emergency_contact,
        "qualification": user.qualification,
        "region": user.region,
        "availability": user.availability
    }), 200

@auth_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_profile():
    """Update profile but protect signup details"""
    user_id = get_user_id()
    user = User.query.get(user_id)
    if not user:
        return jsonify({"msg": "User not found"}), 404
        
    data = request.get_json()
    
    # PROTECT SIGNUP DETAILS (Do not allow changing these)
    signup_details = ['full_name', 'email', 'phone', 'role']
    for detail in signup_details:
        if detail in data and data[detail] != getattr(user, detail):
            return jsonify({"msg": f"Cannot change signup detail: {detail}"}), 400

    # Allow changing other fields
    user.location = data.get('location', user.location)
    user.medical_history = data.get('medical_history', user.medical_history)
    user.chronic_conditions = data.get('chronic_conditions', user.chronic_conditions)
    user.emergency_contact = data.get('emergency_contact', user.emergency_contact)
    user.qualification = data.get('qualification', user.qualification)
    user.region = data.get('region', user.region)
    user.availability = data.get('availability', user.availability)
    
    db.session.commit()
    return jsonify({"msg": "Profile updated successfully"}), 200
@auth_bp.route('/doctors', methods=['GET'])
@jwt_required()
def list_doctors():
    """List all available doctors"""
    doctors = User.query.filter_by(role='doctor').all()
    return jsonify([
        {
            "id": d.id,
            "full_name": d.full_name,
            "qualification": d.qualification,
            "region": d.region,
            "availability": d.availability
        } for d in doctors
    ]), 200
