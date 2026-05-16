from flask import Flask
from flask_cors import CORS
from config import Config
from werkzeug.security import generate_password_hash,check_password_hash
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
CORS(app)


from admin_api import *


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
        admin = Users.query.filter_by(role="admin").first()
        if not admin:
            admin = Users(
                name="admin1",
                email="admin1@mail.com",
                phone="222",
                password=generate_password_hash("admin1"),
                role="admin"
            )
            db.session.add(admin)
            db.session.commit()
    app.run(debug=True, port=5001)