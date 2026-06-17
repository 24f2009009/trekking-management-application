from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app,cache
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash
from datetime import datetime,UTC,timedelta
from dateutil.parser import isoparse
from staff_methods import is_trek_conflicting

# check done
@app.route("/api/staff",methods=["GET"])
@jwt_required()
@cache.cached(timeout=60)
def get_staff_home_data():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    total_active_trekkers = Users.query.filter_by(
        role="trekker",
        status="active"
    ).count()

    data = {
        "total_registered_users":total_active_trekkers}
    
    return jsonify({
        "msg":"staff home data fetched with success",
        "data":data
    }),200


#check done
@app.route("/api/staff/login",methods=["POST"])
def staff_login():
    data = request.get_json() or {}
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "msg": "both email and password are required"
        }),400

    staff = Users.query.filter_by(email=email, role="staff",status="active").first()

    if not staff or not check_password_hash(staff.password, password):
        return jsonify({
            "msg": "invalid email or password"
        }),401

    access_token = create_access_token(
        identity=str(staff.id),
        additional_claims={"role": staff.role}
    )
    
    return jsonify({
        "msg": "login success",
        "token": access_token,
        "data": {
            "email": email,
            "phone": staff.phone
        }
    }),200
    

#check done
@app.route("/api/staff/assigned-treks",methods=["GET"])
@jwt_required()
@cache.cached(timeout=15)
def get_all_assigned_treks():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404

    assigned_treks = AssignedTreks.query.filter_by(staff_id=int(get_jwt_identity())).all()
    if not assigned_treks:
        return jsonify({
            "msg":"no treks assigned yet"
        }),404

    data = []
    for assigned_trek in assigned_treks:
        route = assigned_trek.route
        assigned_to = len(route.assignedtreks)
        data.append({
            "route_id":route.id,
            "name":route.name,
            "location":route.location,
            "total_hours":route.total_hours,
            "total_kms":route.total_kms,
            "description":route.description,
            "difficulty":route.difficulty,
            "assigned_to":assigned_to
        })
    
    return jsonify({
        "msg":"assigned routes fetched with success",
        "data":data
    }),200


#check done
@app.route("/api/staff/treks",methods=["POST"])
@jwt_required()
def plan_treks():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff role required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404

    data = request.get_json() or {}
    route_id = data.get("route_id")
    raw_start_date = data.get("start_date")
    max_slots = data.get("max_slots")
    total_cost = data.get("total_cost")

    if not all([route_id, raw_start_date, max_slots, total_cost]):
        return jsonify({
            "msg": "missing required fields (route_id, start_date, max_slots, total_cost)"
        }),400
    
    try:
        clean_route_id = int(route_id)
        clean_max_slots = int(max_slots)
        clean_total_cost = float(total_cost)
    except (ValueError, TypeError):
        return jsonify({
            "msg": "invalid format for route_id, max_slots, or total_cost"
        }),400

    route = TrekRoutes.query.filter_by(id=clean_route_id, status="active").first()
    if not route:
        return jsonify({
            "msg": "trek route not found"
        }),404
    
    try:
        start_date = isoparse(raw_start_date)
    except (ValueError, TypeError):
        return jsonify({
            "msg": "invalid ISO start_date string format"
        }), 400

    end_date = start_date + timedelta(hours=route.total_hours)
    now = datetime.now(UTC)

    # to check if date is timezone aware
    if start_date.tzinfo is None:
        start_date = start_date.replace(tzinfo=UTC)

    if start_date <= now:
        return jsonify({
            "msg": "start time must be after current time"
        }),400
    
    if is_trek_conflicting(clean_route_id, start_date, end_date):
        return jsonify({
            "msg": "trek date conflicts with an existing trek"
        }),400
    
    trek = Treks(
        route_id=clean_route_id,
        created_by=int(get_jwt_identity()),
        start_date=start_date,
        end_date=end_date,
        max_slots=clean_max_slots,
        available_slots=clean_max_slots,
        total_cost=clean_total_cost
    )

    notif = Notifications(
        recipient_id=int(get_jwt_identity()),
        notif_type="TREK_CREATED",
        message="trek was created with success"
    )

    try:
        db.session.add(trek)
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred."
        }),500
    
    return jsonify({
        "msg":"trek was created with success"
    }),201


# check done
@app.route("/api/staff/treks",methods=["PATCH"])
@jwt_required()
def update_status_of_trek():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    data = request.get_json() or {}
    trek_id = data.get("trek_id")

    if trek_id is None:
        return jsonify({
            "msg": "trek_id field is required"
        }),400

    trek = Treks.query.filter_by(id=trek_id).first()
    if not trek:
        return jsonify({
            "msg": "trek not found"
        }),404    
    
    if "slots" in data:
        try:
            slots = int(data.get("slots"))
        except (ValueError, TypeError):
            return jsonify({
                "msg": "slots must be a valid integer"
            }), 400

        if slots <= 0 and trek.status not in ("pending", "approved", "opened"):
            return jsonify({
                "msg": "can only increase max slots for active treks"
            }), 400

        trek.max_slots += slots
        trek.available_slots += slots

    if "status" in data and data.get("status"):
        status = data.get("status").strip()
        staff_id = trek.created_by

        if status == "opened":
            if trek.status != "approved":
                return jsonify({ "msg": "invalid status update for the trek" }), 400
            trek.status = "opened"
        
        elif status == "closed":
            if trek.status not in ["pending", "approved", "opened"]:
                return jsonify({ "msg": "invalid status update for the trek" }),400
                
            trek.status = "closed"
            for booking in trek.bookings:
                booking.status = "cancelled"
                booking.payment_status = "refunded" if booking.payment_status == "paid" else "pending"
                
                notif = Notifications(
                    recipient_id=booking.user_id,
                    sender_id=staff_id,
                    notif_type="CANCELLED_BOOKING",
                    message="we are sorry to cancel the your trek booking, if you already paid then the money will be refunded to you in 4-5 business days"
                )
                db.session.add(notif)

        elif status == "completed":
            if trek.status != "started":
                return jsonify({ "msg": "invalid status update for the trek" }),400
                
            trek.status = "completed"
            for booking in trek.bookings:
                booking.status = "completed" if booking.status != "cancelled" else booking.status
                
                notif = Notifications(
                    recipient_id=booking.user_id,
                    sender_id=staff_id,
                    notif_type="COMPLETED_BOOKING",
                    message="we hope that you enjoyed the trekking, if payment not done, please do it as early as possible to continue booking more treks"
                )
                db.session.add(notif)

        elif status == "started":
            if trek.status != "opened":    
                return jsonify({ "msg": "invalid status update for the trek" }),400
                
            trek.status = "started"
            for booking in trek.bookings:
                notif = Notifications(
                    recipient_id=booking.user_id,
                    sender_id=staff_id,
                    notif_type="TREK_STARTED",
                    message="we hope that you are at the trek, if not the trek has already started"
                )
                db.session.add(notif)
        
        else:
            return jsonify({
                "msg": "invalid status provided"
            }), 400

    try:    
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred."
        }),500

    return jsonify({
        "msg":"trek updated with success"
    }),200


#check done
@app.route("/api/staff/treks/<status>",methods=["GET"])
@jwt_required()
@cache.cached(timeout=15)
def get_treks_by_status(status):
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    clean_status = status.strip()
    valid_statuses = {"pending", "approved", "opened", "closed", "completed", "started", "all"}
    if clean_status not in valid_statuses:
        return jsonify({
            "msg": "invalid status provided"
        }), 400
    
    staff_id = int(get_jwt_identity())

    if clean_status == "all":
        treks = Treks.query.filter_by(created_by=staff_id).order_by(Treks.start_date.desc()).all()
    else:
        treks = Treks.query.filter_by(created_by=staff_id,
                                      status=clean_status).order_by(Treks.start_date.desc()).all()
    
    if not treks:
        return jsonify({
            "msg": "no treks found matching this criteria"
        }),404

    data = []
    for trek in treks:
        route = trek.route
        total_bookings = trek.max_slots - trek.available_slots
        data.append({
            "trek_id":trek.id,
            "name":route.name,
            "location":route.location,
            "total_hours":route.total_hours,
            "total_kms":route.total_kms,
            "difficulty":route.difficulty,
            "start_date":trek.start_date.replace(tzinfo=UTC).isoformat(),
            "end_date":trek.end_date.replace(tzinfo=UTC).isoformat(),
            "max_slots":trek.max_slots,
            "total_cost":trek.total_cost,
            "status":trek.status,
            "total_bookings":total_bookings
        })

    return jsonify({
        "msg":"treks fetched by status with success",
        "data":data
    }),200


#check done
@app.route("/api/staff/bookings/<int:trek_id>",methods=["GET"])
@jwt_required()
def get_all_bookings_for_a_trek(trek_id):
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    trek_exists = Treks.query.filter_by(id=trek_id).first()
    if not trek_exists:
        return jsonify({
            "msg": "trek not found"
        }),404
    
    bookings = trek_exists.bookings
    if not bookings:
        return jsonify({
            "msg":"no bookings found"
        }),404

    data = []
    for booking in bookings:
        trekker = booking.user
        data.append({
            "booking_id":booking.id,
            "trekker_name":trekker.name,
            "trekker_email":trekker.email,
            "trekker_phone":trekker.phone,
            "booking_date":booking.booking_date,
            "booking_status":booking.status,
            "payment_status":booking.payment_status
        })
    
    return jsonify({
        "msg":"trekker bookings fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/staff/cancel-booking",methods=["PATCH"])
@jwt_required()
def cancel_booking():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    data = request.get_json() or {}
    raw_booking_id = data.get("booking_id")

    if raw_booking_id is None:
        return jsonify({
            "msg": "booking_id field is required"
        }),400
    
    try:
        booking_id = int(raw_booking_id)
    except (ValueError, TypeError):
        return jsonify({
            "msg": "booking_id must be a valid integer"
        }),400

    booking = Bookings.query.filter_by(id=booking_id).first()
    if not booking:
        return jsonify({
            "msg": "booking not found"
        }),404
    
    if booking.status != "booked":
        return jsonify({
            "msg": "cannot cancel booking"
        }),400
    
    booking.status = "cancelled"
    if booking.payment_status == "paid":
        booking.payment_status = "refunded"

    if booking.trek:
        booking.trek.available_slots += 1
    
    notif = Notifications(
        recipient_id=booking.user_id,
        sender_id=int(get_jwt_identity()),
        notif_type="CANCELLED_BOOKING",
        message="your booking was cancelled if already paid refund will arrive in 4-5 business days"
    )

    try:
        db.session.add(notif)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred."
        }),500

    return jsonify({
        "msg":"booking cancelled with success"
    }),200


@app.route("/api/staff/payment-done",methods=["PATCH"])
@jwt_required()
def mark_payment_done():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "msg":"staff access required"
        }),403
    
    staff = Users.query.filter_by(id=int(get_jwt_identity()),role="staff",status="active").first()
    if not staff:
        return jsonify({
            "msg":"staff not found"
        }),404
    
    data = request.get_json() or {}
    raw_booking_id = data.get("booking_id")

    if raw_booking_id is None:
        return jsonify({
            "msg": "booking_id field is required"
        }),400
    
    try:
        booking_id = int(raw_booking_id)
    except (ValueError, TypeError):
        return jsonify({
            "msg": "booking_id must be a valid integer"
        }),400

    booking = Bookings.query.filter_by(id=booking_id).first()
    if not booking:
        return jsonify({
            "msg": "booking not found"
        }),404

    if booking.payment_status != "pending":
        return jsonify({
            "msg":"payment already done, cannot do again"
        }),400
    
    booking.payment_status = "paid"

    try:
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({
            "msg": "an unexpected error occurred."
        }),500

    return jsonify({
        "msg":"payment done with success"
    }),200