from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash,generate_password_hash



@app.route("/api/trekker",methods=["GET"])
@jwt_required()
def get_some_trekker_data():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"trekker role required"
        }),403
    
    return jsonify({
        "message":"trekker page live"
    }),200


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


@app.route("/api/trekker/trek-routes",methods=["GET"])
@jwt_required()
def get_all_available_routes():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"trekker role required"
        }),403
    

    routes = TrekRoutes.query.filter_by(status="active").all()
    if len(routes) == 0:
        return jsonify({
            "message":"no treks found"
        }),404

    data = []
    for route in routes:
        data.append({
            "route_id":route.id,
            "name":route.name,
            "location":route.location,
            "total_hours":route.total_hours,
            "total_kms":route.total_kms,
            "description":route.description,
            "difficulty":route.difficulty,
        })
    
    return jsonify({
        "message":"treks fetched with success",
        "data":data
    })


@app.route("/api/trekker/treks/<int:id>",methods=["GET"])
@jwt_required()
def get_all_available_treks(id):
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"trekker role required"
        }),403
    
    treks = Treks.query.filter_by(route_id=int(id),status="opened").all()
    if len(treks) == 0:
        return jsonify({
            "message":"no open treks found"
        }),404
    
    data = []
    for trek in treks:
        data.append({
            "trek_id":trek.id,
           "route_id":trek.route_id,
           "start_date":trek.start_date,
           "end_date":trek.end_date,
           "available_slots":trek.available_slots,
           "total_cost":trek.total_cost
        })
    
    return jsonify({
        "message":"open treks fetched with success",
        "data":data
    }),200


@app.route("/api/trekker/bookings",methods=["POST"])
@jwt_required()
def make_a_booking():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"trekker role required"
        }),403
    
    data = request.get_json()
    trek = Treks.query.filter_by(id=data.get("trek_id")).first()
    if not trek:
        return jsonify({
            "message":"trek not found"
        }),404
    if trek.available_slots <= 0:
        return jsonify({
            "message":"no slots available on trek"
        }),400
    
    booking = Bookings.query.filter_by(user_id=int(get_jwt_identity()),
                                       trek_id=data.get("trek_id"),
                                       status="booked").first()
    if booking:
        return jsonify({
            "message":"booking already done"
        }),400
    
    booking = Bookings(
        user_id = int(get_jwt_identity()),
        trek_id = data.get("trek_id"),
        payment_status = data.get("payment_status")
    )

    trek.available_slots -= 1

    try:
        db.session.add(booking)
        db.session.commit()
    except Exception as e:
        print(e)
        db.session.rollback()
    
    return jsonify({
        "message":"booking done with success"
    }),200
    

@app.route("/api/trekker/bookings/<status>",methods=["GET"])
@jwt_required()
def get_all_bookings_by_status(status):
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "message":"trekker role required"
        }),403
    
    if status not in ["booked","completed","cancelled"]:
        return jsonify({
            "invalid status provided"
        }),400
        
    bookings = Bookings.query.filter_by(user_id=int(get_jwt_identity()),
                                        status=status).all()
    
    if len(bookings) == 0:
        return jsonify({
            "message":"no booking found"
        }),404
    
    data = []
    for booking in bookings:
        user = booking.user
        trek = booking.trek
        route = trek.route
        data.append({
            "booking_id":booking.id,
            "trekker_name":user.name,
            "trekker_email":user.email,
            "route_name":route.name,
            "route_location":route.location,
            "route_total_hours":route.total_hours,
            "route_total_kms":route.total_kms,
            "route_description":route.description,
            "route_difficulty":route.difficulty,
            "trek_start_date":trek.start_date,
            "trek_end_date":trek.end_date,
            "trek_total_cost":trek.total_cost,
            "booking_date":booking.booking_date,
            "booking_status":booking.status,
            "booking_payment_status":booking.payment_status
        })

    return jsonify({
        "message":"bookings fetched with success",
        "data":data
    }),200