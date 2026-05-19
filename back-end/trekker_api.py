from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash,generate_password_hash



@app.route("/api/trekker",methods=["POST"])
def trekker_register():
    data = request.get_json()

    trekker = Users.query.filter_by(email=data.get("email"),role="trekker").first()
    if trekker:
        return jsonify({
            "message":"trekker with email already exists"
        }),409

    trekker = Users(
        name = data.get("name"),
        email = data.get("email"),
        phone = data.get("phone"),
        password = generate_password_hash(data.get("password")),
        role = "trekker"
    )

    try:
        db.session.add(trekker)
        db.session.commit()
    except:
        db.session.rollback()

    return jsonify({
        "message":"trekker added with success"
    }),201


@app.route("/api/trekker",methods=["PATCH"])
@jwt_required()
def update_trekker_details():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"role trekker required"
        }),403


    data = request.get_json()
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),
                    role="trekker").first()
    if not trekker:
        return jsonify({
            "message":"trekker not found"
        }),404

    if data.get("email").strip():
        trekker.email = data.get("email").strip()
    
    if data.get("name").strip():
        trekker.name = data.get("name").strip()

    if data.get("phone").strip():
        trekker.phone = data.get("phone").strip()
    
    if data.get("password").strip():
        trekker.password = generate_password_hash(data.get("password").strip())
    
    notif = Notifications(
        recipient_id=int(get_jwt_identity()),
        notif_type = "DETAIL_UPDATE",
        message="Your details were updated with success"
    )
    
    try:
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
    
    return jsonify({
        "message":"trekker update success"
    }),200


@app.route("/api/trekker/login",methods=["POST"])
def trekker_login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if email and password:
        trekker = Users.query.filter_by(email=email,role="trekker").first()
        if trekker and check_password_hash(trekker.password,password):
            access_token = create_access_token(identity=str(trekker.id),additional_claims={"role":trekker.role})
            return jsonify({
                "message":"Login success",
                "token":access_token,
                "data":{
                    "email":email,
                    "phone":trekker.phone
                }
            }),201 
        else:
            return jsonify({
                "message":"trekker not found!"
            }),404
    else:
        return jsonify({
            "message":"both email and password are required"
        }),400