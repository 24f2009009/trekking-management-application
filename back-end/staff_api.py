from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash



@app.route("/api/staff/login",methods=["POST"])
def staff_login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email and password:
        staff = Users.query.filter_by(email=email,role="staff").first()
        if staff and check_password_hash(staff.password,password):
            access_token = create_access_token(identity=str(staff.id),additional_claims={"role":staff.role})
            return jsonify({
                "message":"Login success",
                "token":access_token,
                "data":{
                    "email":email,
                    "phone":staff.phone
                }
            }),201 
        else:
            return jsonify({
                "message":"staff not found!"
            }),404
    else:
        return jsonify({
            "message":"both email and password are required"
        }),400