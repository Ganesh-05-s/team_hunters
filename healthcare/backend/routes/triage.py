from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import db
from models.health_data import TriageResult
from ai.triage_model import triage_classifier

triage_bp = Blueprint('triage', __name__)

@triage_bp.route('/analyze', methods=['POST'])
@jwt_required()
def triage_analyze():
    """Predicts healthcare triage severity for a given symptom description"""
    data = request.get_json()
    user_id = int(get_jwt_identity())
    
    # Classification logic: analyze symptoms
    result = triage_classifier.analyze(data['symptoms'])
    
    # Save the history to the database
    new_triage = TriageResult(
        patient_id=user_id,
        symptoms=data['symptoms'],
        severity=result['severity'],
        recommendation=result['recommendation']
    )
    
    db.session.add(new_triage)
    db.session.commit()
    
    return jsonify({
        "id": new_triage.id,
        "severity": result['severity'],
        "recommendation": result['recommendation'],
        "color": result['color']
    }), 200
