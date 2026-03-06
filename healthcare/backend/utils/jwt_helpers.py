
from flask_jwt_extended import get_jwt_identity, get_jwt

def get_user_id():
    identity = get_jwt_identity()
    if isinstance(identity, dict):
        return int(identity.get('id'))
    return int(identity)

def get_user_role():
    claims = get_jwt()
    if 'role' in claims:
        return claims['role']
    identity = get_jwt_identity()
    if isinstance(identity, dict):
        return identity.get('role')
    return None

def get_user_region():
    claims = get_jwt()
    if 'region' in claims:
        return claims['region']
    identity = get_jwt_identity()
    if isinstance(identity, dict):
        return identity.get('region')
    return None
