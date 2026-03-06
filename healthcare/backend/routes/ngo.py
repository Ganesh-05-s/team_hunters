from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from models.user import User, db
from models.health_data import IoTReading, TriageResult
from models.resource import HealthFacility, NGOResource

ngo_bp = Blueprint('ngo', __name__)

@ngo_bp.route('/dashboard', methods=['GET'])
@jwt_required()
def ngo_dashboard():
    """Aggregate analytics for NGO managers and administrators"""
    user = get_jwt_identity()
    if user['role'] != 'ngo':
        return jsonify({"msg": "Access Denied"}), 403
        
    # Example disease trend analysis based on triage results
    triage_counts = db.session.query(TriageResult.severity, db.func.count(TriageResult.id)).group_by(TriageResult.severity).all()
    
    # Resource availability summary
    facility_summary = HealthFacility.query.all()
    resource_stock = NGOResource.query.all()
    
    return jsonify({
        "disease_trends": [
            {
                "severity": t[0], "count": t[1]
            } for t in triage_counts
        ],
        "resource_stock": [
            {
                "id": r.id, "ngo": r.ngo_name, "type": r.resource_type, "count": r.quantity, 
                "region": r.region, "last_updated": r.last_updated.strftime("%Y-%m-%d")
            } for r in resource_stock
        ],
        "facility_status": [
            {
                "id": f.id, "name": f.name, "type": f.facility_type, 
                "is_operational": f.is_operational, "updated": f.last_updated.strftime("%Y-%m-%d")
            } for f in facility_summary
        ],
        "heatmap_data": [
            {
                "lat": f.latitude, "lng": f.longitude, "name": f.name
            } for f in facility_summary
        ]
    })

@ngo_bp.route('/resource', methods=['POST'])
@jwt_required()
def update_ngo_resource():
    """Update stock levels for an NGO inventory item"""
    data = request.get_json()
    resource = NGOResource.query.filter_by(id=data['id']).first()
    if resource:
        resource.quantity = data['quantity']
        db.session.commit()
        return jsonify({"msg": "Resource updated"}), 200
    
    return jsonify({"msg": "Resource not found"}), 404
