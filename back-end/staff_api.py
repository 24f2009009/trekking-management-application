from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash
from datetime import datetime,UTC,timedelta
from dateutil.parser import isoparse
from staff_methods import is_trek_conflicting


@app.route("/api/staff",methods=["GET"])
@jwt_required()
def get_staff_home_data():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403
    
    trekkers = Users.query.filter_by(
        role="trekker",
        status="active"
    ).all()

    data = {
        "total_registered_users":len(trekkers),}
    
    return jsonify({
        "message":"staff home data fetched with success",
        "data":data
    }),200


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
    

@app.route("/api/staff/assigned-treks",methods=["GET"])
@jwt_required()
def get_all_assigned_treks():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403


    assigned_treks = AssignedTreks.query.filter_by(staff_id=int(get_jwt_identity())).all()
    if len(assigned_treks) == 0:
        return jsonify({
            "message":"no treks assigned yet"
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
            "typical_staff_required":route.typical_staff_required,
            "assigned_to":assigned_to
        })
    
    return jsonify({
        "message":"assigned routes fetched with success",
        "data":data
    }),200


@app.route("/api/staff/treks",methods=["POST"])
@jwt_required()
def plan_treks():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403

    data = request.get_json()

    route = TrekRoutes.query.filter_by(id=int(data.get("route_id")),
                                       status="active").first()
    if not route:
        return jsonify({
            "message":"trek route not found"
        }),404
    
    start_date = isoparse(data.get("start_date"))
    end_date = start_date + timedelta(hours=route.total_hours)
    now = datetime.now(UTC)

    if start_date <= now:
        return jsonify({
            "message":"start time must be after current time"
        }),400
    
    if is_trek_conflicting(int(data.get("route_id")),
                           start_date,
                           end_date):
        return jsonify({
            "message":"trek date conflicts with an existing trek"
        }),400
    
    trek = Treks(
        route_id=int(data.get("route_id")),
        created_by=int(get_jwt_identity()),
        start_date=start_date,
        end_date=end_date,
        max_slots=data.get("max_slots"),
        available_slots=data.get("max_slots"),
        total_cost=data.get("total_cost"),
    )

    notif = Notifications(
        recipient_id=int(get_jwt_identity()),
        notif_type="TREK_CREATED",
        message="trek was created with success",
    )

    try:
        db.session.add(trek)
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
    

    return jsonify({
        "message":"trek was created with success"
    }),200


@app.route("/api/staff/treks",methods=["PATCH"])
@jwt_required()
def update_status_of_trek():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403
    
    data = request.get_json()

    trek = Treks.query.filter_by(id=data.get("trek_id")).first()
    if not trek:
        return jsonify({
            "message":"trek not found"
        }),404    
    
    if data.get("slots"):
        slots = int(data.get("slots"))
        if slots <= 0 and trek.status not in ("pending","approved","opened"):
            return jsonify({
                "can only increase max slots for active treks"
            }),400
        trek.max_slots += slots

    
    if data.get("status"):
        status = data.get("status").strip()

        if status == "opened":
            if trek.status == "approved":
                trek.status = "opened"
            else:
                return jsonify({
                    "message":"invalid status update for the trek"
                }),400
        
        elif status == "closed":
            if trek.status == "pending" or trek.status == "approved" or trek.status == "opened":
                #have to add a function that will cancel all bookings
                trek.status = "closed"
                bookings = trek.bookings
                for booking in bookings:
                    booking.status = "cancelled"
                    booking.payment_status = "refunded" if booking.payment_status == "paid" else "pending"
                    notif = Notifications(
                        recipient_id = booking.user_id,
                        sender_id = trek.created_by,
                        notif_type = "CANCELLED_BOOKING",
                        message = "we are sorry to cancel the your trek booking, if you already paid then the money will be refunded to you in 4-5 business days"
                    )
                    db.session.add(notif)
            else:
                return jsonify({
                    "message":"invalid status update for the trek"
                }),400

        elif status == "completed":
            if trek.status == "started":
                #have to add a function that will mark bookings as complete
                trek.status = "completed"
                bookings = trek.bookings
                for booking in bookings:
                    booking.status = "completed"
                    notif = Notifications(
                        recipient_id = booking.user_id,
                        sender_id = trek.created_by,
                        notif_type = "COMPLETED_BOOKING",
                        message = "we hope that you enjoyed the trekking, if payment not done, please do it as early as possible to continue booking more treks"
                    )
                    db.session.add(notif)
            else:
                return jsonify({
                    "message":"invalid status update for the trek"
                }),400

        elif status == "started":
            if trek.status == "opened":    
                trek.status = "started"
                bookings = trek.bookings
                for booking in bookings:
                    notif = Notifications(
                        recipient_id = booking.user_id,
                        sender_id = trek.created_by,
                        notif_type = "TREK_STARTED",
                        message = "we hope that you are at the trek, if not the trek has already started"
                    )
                    db.session.add(notif)
            else:
                return jsonify({
                    "message":"invalid status update for the trek"
                }),400
        
        else:
            return jsonify({
                "message":"Invalid status provided"
            })

    try:    
        db.session.commit()
    except Exception as e:
        print(e)
        db.session.rollback()


    return jsonify({
        "message":"trek updated with success"
    }),200


@app.route("/api/staff/treks/<status>",methods=["GET"])
@jwt_required()
def get_treks_by_status(status):
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403
    
    if status.strip() not in {"pending","approved","opened","closed","completed","started","all"}:
        return jsonify({
            "message":"invalid status provided"
        }),400
    
    if status.strip() == "all":
        treks = Treks.query.filter_by(created_by=int(get_jwt_identity())).all()
    else:
        treks = Treks.query.filter_by(created_by=int(get_jwt_identity()),
                                      status=status.strip()).all()
    
    data = []
    for trek in treks:
        route = trek.route
        total_bookings = len(trek.bookings)
        data.append({
            "trek_id":trek.id,
            "name":route.name,
            "location":route.location,
            "total_hours":route.total_hours,
            "total_kms":route.total_kms,
            "difficulty":route.difficulty,
            "start_date":trek.start_date,
            "end_date":trek.end_date,
            "max_slots":trek.max_slots,
            "total_cost":trek.total_cost,
            "status":trek.status,
            "total_bookings":total_bookings
        })

    return jsonify({
        "message":"treks fetched by status with success",
        "data":data
    }),200


@app.route("/api/staff/bookings/<int:trek_id>",methods=["GET"])
@jwt_required()
def get_all_bookings_for_a_trek(trek_id):
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403
    
    trek = Treks.query.filter_by(id=trek_id).first()
    if not trek:
        return jsonify({
            "message":"trek not found"
        }),404
    
    bookings = trek.bookings
    if len(bookings) == 0:
        return jsonify({
            "message":"no bookings found"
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
        "message":"trekker bookings fetched with success",
        "data":data
    }),200


@app.route("/api/staff/cancel-booking",methods=["PATCH"])
@jwt_required()
def cancel_booking():
    if get_jwt().get("role") != "staff":
        return jsonify({
            "message":"staff role required"
        }),403
    
    booking_id = int(request.get_json().get("booking_id"))
    booking = Bookings.query.filter_by(id=booking_id).first()
    if not booking:
        return jsonify({
            "message":"booking not found"
        }),404
    
    if booking.status != "booked":
        return jsonify({
            "message":"cannot cancel booking"
        }),400
    
    booking.status = "cancelled"
    if booking.payment_status == "paid":
        booking.payment_status = "refunded"
    notif = Notifications(
        recipient_id = booking.user_id,
        sender_id = int(get_jwt_identity()),
        notif_type = "CANCELLED_BOOKING",
        message = "your booking was cancelled if already paid refund will arrive in 4-5 business days"
    )

    try:
        db.session.add(notif)
        db.session.commit()
    except Exception as e:
        print(e)
        db.session.rollback()

    return jsonify({
        "message":"booking cancelled with success"
    }),200