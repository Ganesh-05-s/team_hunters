from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from config import Config
from models.user import db
from routes.auth import auth_bp
from routes.patient import patient_bp
from routes.doctor import doctor_bp
from routes.chw import chw_bp
from routes.ngo import ngo_bp
from routes.consultation import consultation_bp
from routes.triage import triage_bp
from routes.chatbot import chatbot_bp
from routes.resources import resources_bp

from routes.sync import sync_bp

app = Flask(__name__)
app.config.from_object(Config)

# Initialize Extensions
CORS(app)
db.init_app(app)
jwt = JWTManager(app)

# Register Blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')
app.register_blueprint(patient_bp, url_prefix='/patient')
app.register_blueprint(doctor_bp, url_prefix='/doctor')
app.register_blueprint(chw_bp, url_prefix='/chw')
app.register_blueprint(ngo_bp, url_prefix='/ngo')
app.register_blueprint(consultation_bp, url_prefix='/consultation')
app.register_blueprint(triage_bp, url_prefix='/triage')
app.register_blueprint(chatbot_bp, url_prefix='/chatbot')
app.register_blueprint(resources_bp, url_prefix='/resources')
app.register_blueprint(sync_bp, url_prefix='/sync')


@app.errorhandler(Exception)
def handle_exception(e):
    app.logger.error(f"Server Error: {str(e)}")
    return jsonify({"msg": "Internal Server Error", "error": str(e)}), 500

@app.route('/health')
def health_check():
    return jsonify({"status": "healthy", "message": "Rural Healthcare Access Platform API is running."})

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    print("\n" + "="*50)
    print("BACKEND SERVER IS RUNNING...")
    print(f"API is reachable at: http://127.0.0.1:8000")
    print("Health check URL: http://127.0.0.1:8000/health")
    print("="*50 + "\n")
    app.run(host='0.0.0.0', debug=True, port=8000)
