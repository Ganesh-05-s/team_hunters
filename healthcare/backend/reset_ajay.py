
from app import app
from models.user import User, db

with app.app_context():
    user = User.query.filter_by(email='ajaymarimuthu07@gmail.com').first()
    if user:
        user.set_password('password')
        db.session.commit()
        print("Password reset for ajaymarimuthu07@gmail.com")
    else:
        print("User not found")
