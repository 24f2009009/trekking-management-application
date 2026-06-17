from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app,cache
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings
from models import db
from werkzeug.security import check_password_hash,generate_password_hash
from datetime import UTC


# check done
@app.route("/api/trekker",methods=["GET"])
@jwt_required()
@cache.cached(timeout=60)
def get_some_trekker_data():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404
    
    return jsonify({
        "msg":"trekker page live"
    }),200


# check done
@app.route("/api/trekker",methods=["POST"])
def trekker_register():
    data = request.get_json() or {}
    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    password = data.get("password")

    if not all([name, email, phone, password]):
        return jsonify({
            "msg": "missing required fields (name, email, phone, password)"
        }), 400

    existing_user = Users.query.filter((Users.email == email) | (Users.phone == phone)).first()
    if existing_user:
        return jsonify({
            "msg": "trekker with email already exists"
        }), 409

    trekker = Users(
        name=name,
        email=email,
        phone=phone,
        password=generate_password_hash(password),
        role="trekker"
    )

    try:
        db.session.add(trekker)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred during registration."
        }), 500

    return jsonify({
        "msg":"trekker added with success"
    }),201


# check done
@app.route("/api/trekker",methods=["PATCH"])
@jwt_required()
def update_trekker_details():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"role trekker required"
        }),403

    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404

    data = request.get_json() or {}
    trekker_id = trekker.id

    trekker = Users.query.filter_by(id=trekker_id, role="trekker").first()
    if not trekker:
        return jsonify({
            "msg": "trekker not found"
        }),404
    
    email = data.get("email")
    name = data.get("name")
    phone = data.get("phone")
    password = data.get("password")

    if email and email.strip():
        clean_email = email.strip()
        conflict = Users.query.filter(Users.email == clean_email, Users.id != trekker_id).first()
        if conflict:
            return jsonify({ "msg": "email already in use by another user" }), 409
        trekker.email = clean_email
    
    if name and name.strip():
        trekker.name = name.strip()

    if phone and phone.strip():
        clean_phone = phone.strip()
        conflict = Users.query.filter(Users.phone == clean_phone, Users.id != trekker_id).first()
        if conflict:
            return jsonify({ "msg": "phone number already in use by another user" }), 409
        trekker.phone = clean_phone
    
    if password and password.strip():
        trekker.password = generate_password_hash(password.strip())
    
    notif = Notifications(
        recipient_id=trekker_id,
        notif_type="DETAIL_UPDATE",
        message="Your details were updated with success"
    )
    
    try:
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred during update."
        }), 500
    
    return jsonify({
        "msg":"trekker update success"
    }),200


# check done
@app.route("/api/trekker/login",methods=["POST"])
def trekker_login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "msg": "both email and password are required"
        }), 400


    trekker = Users.query.filter_by(email=email, role="trekker",status="active").first()
    
    if not trekker or not check_password_hash(trekker.password, password):
        return jsonify({
            "msg": "invalid email or password"
        }), 401
    
    access_token = create_access_token(
        identity=str(trekker.id),
        additional_claims={"role": trekker.role}
    )
    
    return jsonify({
        "msg": "Login success",
        "token": access_token,
        "data": {
            "email": email,
            "phone": trekker.phone
        }
    }), 200


# check done
@app.route("/api/trekker/trek-routes",methods=["GET"])
@jwt_required()
def get_all_available_routes():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404
    
    routes = TrekRoutes.query.filter_by(status="active").all()
    if not routes:
        return jsonify({
            "msg": "no treks found"
        }), 404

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
        "msg":"treks fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/trekker/treks/<int:id>",methods=["GET"])
@jwt_required()
def get_all_available_treks(id):
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404

    treks = Treks.query.filter_by(route_id=id, status="opened").all()
    if not treks:
        return jsonify({
            "msg": "no open treks found"
        }), 404
    
    data = []
    for trek in treks:
        data.append({
            "trek_id":trek.id,
           "route_id":trek.route_id,
           "start_date":trek.start_date.replace(tzinfo=UTC).isoformat(),
           "end_date":trek.end_date.replace(tzinfo=UTC).isoformat(),
           "available_slots":trek.available_slots,
           "total_cost":trek.total_cost
        })
    
    return jsonify({
        "msg":"open treks fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/trekker/bookings",methods=["POST"])
@jwt_required()
def make_a_booking():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404

    data = request.get_json() or {}
    raw_trek_id = data.get("trek_id")
    payment_status = data.get("payment_status")

    if raw_trek_id is None:
        return jsonify({
            "msg": "trek_id field is required"
        }), 400

    try:
        trek_id = int(raw_trek_id)
    except (ValueError, TypeError):
        return jsonify({
            "msg": "trek_id must be a valid integer"
        }), 400

    trek = Treks.query.filter_by(id=trek_id).first()
    if not trek:
        return jsonify({
            "msg": "trek not found"
        }), 404
    
    if trek.available_slots <= 0:
        return jsonify({
            "msg": "no slots available on trek"
        }), 400
    
    trekker_id = int(get_jwt_identity())
    
    existing_booking = Bookings.query.filter_by(
        user_id=trekker_id,
        trek_id=trek_id,
        status="booked"
    ).first()
    
    if existing_booking:
        return jsonify({
            "msg": "booking already done"
        }), 400
    
    clean_payment_status = "pending"
    if payment_status:
        if payment_status.strip() in ["pending", "paid", "refunded"]:
            clean_payment_status = payment_status.strip()
        else:
            return jsonify({
                "msg": "invalid payment_status value provided"
            }), 400
    
    booking = Bookings(
        user_id=trekker_id,
        trek_id=trek_id,
        payment_status=clean_payment_status
    )

    trek.available_slots -= 1

    try:
        db.session.add(booking)
        db.session.commit()
    except Exception as e:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred."
        }), 500
    
    return jsonify({
        "msg":"booking done with success"
    }),201
    

# check done
@app.route("/api/trekker/bookings/<status>",methods=["GET"])
@jwt_required()
@cache.cached(timeout=30)
def get_all_bookings_by_status(status):
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404
    
    clean_status = status.strip()
    if clean_status not in ["booked", "completed", "cancelled"]:
        return jsonify({
            "msg": "invalid status provided"
        }), 400
        
    bookings = Bookings.query.filter_by(user_id=int(get_jwt_identity()),
                                        status=clean_status).order_by(Bookings.booking_date.desc()).all()
    
    if not bookings:
        return jsonify({
            "msg": "no booking found"
        }), 404
    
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
            "trek_start_date":trek.start_date.replace(tzinfo=UTC).isoformat(),
            "trek_end_date":trek.end_date.replace(tzinfo=UTC).isoformat(),
            "trek_total_cost":trek.total_cost,
            "booking_date":booking.booking_date.replace(tzinfo=UTC).isoformat(),
            "booking_status":booking.status,
            "booking_payment_status":booking.payment_status
        })

    return jsonify({
        "msg":"bookings fetched with success",
        "data":data
    }),200


@app.route("/api/trekker/report",methods=["GET"])
@jwt_required()
@cache.cached(timeout=60)
def get_report():
    if get_jwt().get("role") != "trekker":
        return jsonify({
            "msg":"trekker access required"
        }),403
    
    trekker = Users.query.filter_by(id=int(get_jwt_identity()),role="trekker",status="active").first()
    if not trekker:
        return jsonify({"msg":"trekker not found"}),404

    user_id = trekker.id
    from tasks import export_booking_data

    try:
        export_booking_data.delay(user_id)

        return jsonify({
            "msg":"data exported successfully"
        }),202
    except:
        return jsonify({
            "msg":"unexpected error occured"
        }),500