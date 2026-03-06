from models.user import db
from datetime import datetime

class HealthFacility(db.Model):
    __tablename__ = 'health_facilities'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(150), nullable=False)
    facility_type = db.Column(db.String(50), nullable=False) # 'PHC', 'Hospital', 'Medical Camp', 'Ambulance'
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    address = db.Column(db.String(255), nullable=True)
    contact_info = db.Column(db.String(100), nullable=True)
    services_available = db.Column(db.Text, nullable=True) # JSON or list of services
    is_operational = db.Column(db.Boolean, default=True)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)

class NGOResource(db.Model):
    __tablename__ = 'ngo_resources'
    id = db.Column(db.Integer, primary_key=True)
    ngo_name = db.Column(db.String(150), nullable=False)
    resource_type = db.Column(db.String(50), nullable=False) # 'Food', 'Medicine', 'Logistics', 'Water'
    quantity = db.Column(db.String(100), nullable=True)
    region = db.Column(db.String(100), nullable=False)
    last_updated = db.Column(db.DateTime, default=datetime.utcnow)
