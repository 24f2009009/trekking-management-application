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


@app.route("/api/admin/staff",methods=["PATCH"])
@jwt_required()
def update_staff_details():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),401
    
    data = request.get_json()

    staff = Users.query.filter_by(email=data.get("old_email"),role="staff").first()
    if not staff:
        return jsonify({
            "message":"staff member not found"
        }),404

    if data.get("new_email").strip():
        staff.email = data.get("new_email")

    if data.get("name").strip():
        staff.name = data.get("name")
    
    if data.get("phone").strip():
        staff.phone = data.get("phone")

    if data.get("password").strip():
        staff.password = generate_password_hash(data.get("password"))
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
    
    return jsonify({
        "message":"staff updated with success"
    }),200


@app.route("/api/admin/trek-routes",methods=["POST"])
@jwt_required()
def add_trek_route():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),401
    
    data = request.get_json()
    trek_route = TrekRoutes.query.filter_by(name=data.get("name")).first()
    if trek_route:
        return jsonify({
            "message":"trek with name already exists"
        }),409

    trek_route = TrekRoutes(
        name = data.get("name"),
        location = data.get("location"),
        total_days = data.get("total_days"),
        total_kms = data.get("total_kms"),
        description = data.get("description"),
        difficulty = data.get("difficulty"),
    )

    try:
        db.session.add(trek_route)
        db.session.commit()
    except:
        db.session.rollback()
    

    return jsonify({
        "message":"trek route added with success"
    }),201


@app.route("/api/admin/trek-routes",methods=["PATCH"])
@jwt_required()
def update_trek_route():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),401

    data = request.get_json()
    trek_route = TrekRoutes.query.filter_by(name=data.get("old_name")).first()
    if not trek_route:
        return jsonify({
            "message":"trek route not found"
        }),404
    
    if data.get("new_name").strip():
        trek_route.name = data.get("new_name")
    
    if data.get("location").strip():
        trek_route.location = data.get("location")
    
    if data.get("total_days"):
        trek_route.total_days = data.get("total_days")
    
    if data.get("total_kms"):
        trek_route.total_kms = data.get("total_kms")
    
    if data.get("description").strip():
        trek_route.description = data.get("description")
    
    if data.get("difficulty").strip():
        trek_route.difficulty = data.get("difficulty")

    if data.get("status").strip():
        trek_route.status = data.get("status")
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
    

    return jsonify({
        "message":"trek route updated with success"
    }),200