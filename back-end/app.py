from flask import Flask
from flask_cors import CORS
from config import Config
from werkzeug.security import generate_password_hash
from flask_jwt_extended import JWTManager
from models import db,Users
from flask_caching import Cache


app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)
CORS(app)
jwt = JWTManager(app)
cache = Cache(app)


from admin_api import *
from staff_api import *
from trekker_api import *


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