from flask import Blueprint, jsonify, request
from models.resource import HealthFacility, db

resources_bp = Blueprint('resources', __name__)

@resources_bp.route('/nearby', methods=['GET'])
def get_nearby_resources():
    """Returns all available health facilities for map display"""
    lat = request.args.get('lat', type=float)
    lng = request.args.get('lng', type=float)
    dist = request.args.get('distance', default=10, type=float) # placeholder for actual geo-query
    limit = request.args.get('limit', default=20, type=int)
    
    # Simple query: returns all facilities for the prototype
    facilities = HealthFacility.query.limit(limit).all()
    
    return jsonify({
        "facilities": [
            {
                "id": f.id, "name": f.name, "type": f.facility_type, 
                "lat": f.latitude, "lng": f.longitude, "address": f.address,
                "contact": f.contact_info, "is_operational": f.is_operational,
                "services": f.services_available
            } for f in facilities
        ]
    })

@resources_bp.route('/facility/<int:facility_id>', methods=['GET'])
def get_facility_details(facility_id):
    """Returns detailed information about a single healthcare facility"""
    f = HealthFacility.query.get_or_404(facility_id)
    return jsonify({
        "id": f.id, "name": f.name, "type": f.facility_type, 
        "lat": f.latitude, "lng": f.longitude, "address": f.address,
        "contact": f.contact_info, "services": f.services_available,
        "is_operational": f.is_operational
    })
