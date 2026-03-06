from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from offline.sync_handler import sync_handler_instance

sync_bp = Blueprint('sync', __name__)

@sync_bp.route('/push', methods=['POST'])
@jwt_required()
def push_data():
    """Receive bulk data from offline clients and resolve conflicts."""
    data = request.get_json()
    # Handle bulk insertion/update payload
    result = sync_handler_instance.handle_bulk_sync(data)
    return jsonify({
        "msg": "Data pushed successfully",
        "result": result
    }), 200

@sync_bp.route('/pull', methods=['GET'])
@jwt_required()
def pull_data():
    """Retrieve the latest records for the user's region or role from the cloud."""
    # Mock data fetch logic
    return jsonify({
        "msg": "Data pulled successfully",
        "records": []
    }), 200

@sync_bp.route('/conflicts', methods=['GET'])
@jwt_required()
def get_conflict_log():
    """Retrieve history of resolve/unresolved sync conflicts."""
    return jsonify({
        "conflicts": sync_handler_instance.conflict_log
    }), 200
