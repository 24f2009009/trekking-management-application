from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash,generate_password_hash


@app.route("/api/admin",methods=["GET"])
@jwt_required()
def admin_home():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),401
    return jsonify({
        "message":"admin page live"
    })


@app.route("/api/admin/login",methods=["POST"])
def admin_login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email and password:
        admin = Users.query.filter_by(email=email,role="admin").first()
        if admin and check_password_hash(admin.password,password):
            access_token = create_access_token(identity=str(admin.id),additional_claims={"role":admin.role})
            return jsonify({
                "message":"Login success",
                "token":access_token,
                "data":{
                    "email":email,
                    "phone":admin.phone
                }
            }),201
            
        else:
            return jsonify({
                "message":"admin not found!"
            }),404
    else:
        return jsonify({
            "message":"both email and password are required"
        }),400


@app.route("/api/admin/staff",methods=["POST"])
@jwt_required()
def add_staff():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),401
    
    data = request.get_json()
    staff = Users.query.filter_by(email=data.get("email"),role="staff").first()
    if staff:
        return jsonify({
            "message":"staff with email already exists"
        }),409

    staff = Users(
        name = data.get("name"),
        email = data.get("email"),
        phone = data.get("phone"),
        password = generate_password_hash(data.get("password")),
        role = "staff"
    )

    try:
        db.session.add(staff)
        db.session.commit()
    except:
        db.session.rollback()

    return jsonify({
        "message":"staff added with success"
    }),201