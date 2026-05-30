from flask import jsonify
from flask_jwt_extended import create_access_token,get_jwt,get_jwt_identity,jwt_required
from app import app
from flask import request
from models import db,Users,Treks,TrekRoutes,Notifications,Bookings,AssignedTreks
from models import db
from werkzeug.security import check_password_hash,generate_password_hash

# check done
@app.route("/api/admin",methods=["GET"])
@jwt_required()
def admin_home():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    total_treks = Treks.query.count()
    total_staff = Users.query.filter_by(role="staff").count()
    total_trekkers = Users.query.filter_by(role="trekker").count()
    total_bookings = Bookings.query.count()
    
    data = {
        "total_treks":total_treks,
        "total_staff":total_staff,
        "total_trekkers":total_trekkers,
        "total_bookings":total_bookings
    }
    
    return jsonify({
        "message":"admin page live",
        "data": data
    }),200


# check done
@app.route("/api/admin/login",methods=["POST"])
def admin_login():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "message":"both email and password required"
        }),400

    admin = Users.query.filter_by(email=email,role="admin").first()

    if not admin or not check_password_hash(admin.password,password):
        return jsonify({
            "message":"invalid email or password"
        }),401
    
    access_token = create_access_token(
        identity=str(admin.id),
        additional_claims={"role":admin.role}
    )
    
    return jsonify({
        "message":"login success",
        "token":access_token,
        "data":{
            "email":email,
            "phone":admin.phone
        }
    }),200
    

# check done
@app.route("/api/admin/staff",methods=["POST"])
@jwt_required()
def add_staff():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    phone = data.get("phone")
    password = data.get("password")

    if not all([name,email,phone,password]):
        return jsonify({
            "message":"missing required fields (name, email, phone, password)"
        }),400

    existing_user = Users.query.filter((Users.email == email) | (Users.phone == phone)).first()
    
    if existing_user:
        return jsonify({
            "message":"staff with this email or phone already exists"
        }),409
    
    staff = Users(
        name=name,
        email=email,
        phone=phone,
        password=generate_password_hash(password),
        role="staff"
    )

    try:
        db.session.add(staff)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message":"an unexpected error occured"
        }),500

    return jsonify({
        "message":"staff added with success"
    }),201


# check done
@app.route("/api/admin/staff",methods=["PATCH"])
@jwt_required()
def update_staff_details():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json() or {}
    staff_id = data.get("staff_id")

    if staff_id is None:
        return jsonify({
            "message": "staff_id field is required"
        }),400

    staff = Users.query.filter_by(id=staff_id, role="staff").first()
    if not staff:
        return jsonify({
            "message": "staff member not found"
        }),404

    email = data.get("email")
    name = data.get("name")
    phone = data.get("phone")
    password = data.get("password")
    status = data.get("status")

    if email and email.strip():
        clean_email = email.strip()
        conflict = Users.query.filter(Users.email == clean_email, Users.id != staff.id).first()
        if conflict:
            return jsonify({ "message": "Email already in use by another user" }),409
        staff.email = clean_email

    if name and name.strip():
        staff.name = name.strip()
    
    if phone and phone.strip():
        clean_phone = phone.strip()
        conflict = Users.query.filter(Users.phone == clean_phone, Users.id != staff.id).first()
        if conflict:
            return jsonify({ "message": "Phone number already in use by another user" }),409
        staff.phone = clean_phone

    if password and password.strip():
        staff.password = generate_password_hash(password.strip())
    
    if status and status.strip():
        clean_status = status.strip()
        if clean_status in ["active", "inactive", "blacklisted"]:
            staff.status = clean_status
        else:
            return jsonify({
                "message": "invalid status provided"
            }),400

    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message": "An unexpected error occurred during update."
        }), 500
    
    return jsonify({
        "message":"staff updated with success"
    }),200


# check done
@app.route("/api/admin/trek-routes",methods=["POST"])
@jwt_required()
def add_trek_route():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json()
    name = data.get("name")
    location = data.get("location")
    total_hours = data.get("total_hours")
    total_kms = data.get("total_kms")
    description = data.get("description")
    difficulty = data.get("difficulty")

    if not all([name,location,total_hours,total_kms,description,difficulty]):
        return jsonify({
            "message":"missing required fields (name, location, total_hours, total_kms, description, difficulty)"
        }),400

    if difficulty not in ["easy","moderate","hard"]:
        return jsonify({
            "message":"invalid difficulty level. must be 'easy', 'moderate', or 'hard'"
        }),400

    existing_route = TrekRoutes.query.filter_by(name=name).first()
    if existing_route:
        return jsonify({
            "message":"trek with name already exists"
        }),409

    trek_route = TrekRoutes(
        name=name,
        location=location,
        total_hours=float(total_hours),
        total_kms=float(total_kms),
        description=description,
        difficulty=difficulty
    )

    try:
        db.session.add(trek_route)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message":"an unexpected error occurred"
        }),500
    
    return jsonify({
        "message":"trek route added with success"
    }),201


# check done
@app.route("/api/admin/trek-routes",methods=["PATCH"])
@jwt_required()
def update_trek_route():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403

    data = request.get_json() or {}
    route_id = data.get("route_id")

    if route_id is None:
        return jsonify({
            "message": "route_id field is required"
        }),400

    trek_route = TrekRoutes.query.filter_by(id=route_id).first()
    if not trek_route:
        return jsonify({
            "message": "trek route not found"
        }),404
    
    name = data.get("name")
    location = data.get("location")
    total_hours = data.get("total_hours")
    total_kms = data.get("total_kms")
    description = data.get("description")
    difficulty = data.get("difficulty")
    status = data.get("status")

    if name and name.strip():
        clean_name = name.strip()
        conflict = TrekRoutes.query.filter(TrekRoutes.name == clean_name, TrekRoutes.id != trek_route.id).first()
        if conflict:
            return jsonify({ "message": "a trek route with this name already exists" }),409
        trek_route.name = clean_name
    
    if location and location.strip():
        trek_route.location = location.strip()
    
    if total_hours is not None:
        try:
            trek_route.total_hours = float(total_hours)
        except (ValueError, TypeError):
            return jsonify({ "message": "total_hours must be a valid number" }),400
    
    if total_kms is not None:
        try:
            trek_route.total_kms = float(total_kms)
        except (ValueError, TypeError):
            return jsonify({ "message": "total_kms must be a valid number" }),400
    
    if description and description.strip():
        trek_route.description = description.strip()
    
    if difficulty and difficulty.strip():
        clean_difficulty = difficulty.strip()
        if clean_difficulty in ["easy", "moderate", "hard"]:
            trek_route.difficulty = clean_difficulty
        else:
            return jsonify({ "message": "invalid difficulty level. must be 'easy', 'moderate', or 'hard'" }),400

    if status and status.strip():
        clean_status = status.strip()
        if clean_status in ["active", "inactive"]:
            trek_route.status = clean_status
        else:
            return jsonify({ "message": "invalid status level. must be 'active' or 'inactive'" }),400
    
    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message": "an unexpected error occurred during update."
        }),500
    
    return jsonify({
        "message":"trek route updated with success"
    }),200


# check done
@app.route("/api/admin/assign-treks",methods=["POST"])
@jwt_required()
def assign_treks():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json()
    staff_id = data.get("staff_id")
    route_id = data.get("route_id")
    
    if staff_id is None or route_id is None:
        return jsonify({
            "message": "missing required fields (staff_id, route_id)"
        }),400
    
    try:
        staff_id = int(staff_id)
        route_id = int(route_id)
    except (ValueError, TypeError):
        return jsonify({
            "message": "staff_id and route_id must be integers"
        }), 400

    staff = Users.query.filter_by(id=staff_id, role="staff", status="active").first()
    if not staff:
        return jsonify({
            "message": "staff not found"
        }),404
    
    route_exists = TrekRoutes.query.filter_by(id=route_id).first()
    if not route_exists:
        return jsonify({
            "message": "trek route not found"
        }),404

    existing_assignment = AssignedTreks.query.filter_by(staff_id=staff_id, route_id=route_id).first()
    if existing_assignment:
        return jsonify({
            "message": "trek already assigned to the staff"
        }), 409

    assign_trek = AssignedTreks(
        staff_id=staff_id,
        route_id=route_id
    )

    staff.active_assignments += 1

    notif = Notifications(
        recipient_id=staff_id,
        sender_id=int(get_jwt_identity()),
        notif_type="TREK_ASSIGNED",
        message="trek was assigned succesfully"
    )

    try:
        db.session.add(assign_trek)
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message": "an unexpected error occurred."
        }), 500
    
    return jsonify({
        "message":"trek assigned with success to staff"
    }),201
    

# check done
@app.route("/api/admin/trek-routes/<status>",methods=["GET"])
@jwt_required()
def get_all_trek_routes(status):
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403

    clean_status = status.strip()
    
    if clean_status not in ["all","active","inactive"]:
        return jsonify({
            "message":"invalid status provided"
        }),400
    
    if clean_status == "all":
        trek_routes = TrekRoutes.query.all()
    else:
        trek_routes = TrekRoutes.query.filter_by(status=clean_status).all()
    
    if not trek_routes:
        return jsonify({
            "message":"no trek found"
        }),404
    
    data = []
    for trek_route in trek_routes:
        assigned_count = len(trek_route.assignedtreks)
        data.append({
            "route_id":trek_route.id,
            "name":trek_route.name,
            "location":trek_route.location,
            "total_hours":trek_route.total_hours,
            "total_kms":trek_route.total_kms,
            "description":trek_route.description,
            "difficulty":trek_route.difficulty,
            "assigned_to":assigned_count
        })
    
    return jsonify({
        "message":"trek routes fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/admin/staff/<status>",methods=["GET"])
@jwt_required()
def get_all_staff_members(status):
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403

    clean_status = status.strip()
    if clean_status not in ["all", "active", "inactive", "blacklisted"]:
        return jsonify({
            "message": "invalid status provided"
        }),400

    if clean_status == "all":
        staff_members = Users.query.filter_by(role="staff").all()
    else:
        staff_members = Users.query.filter_by(status=clean_status, role="staff").all()
    
    if not staff_members:
        return jsonify({
            "message": "no staff found"
        }),404
    
    data = []
    for staff_member in staff_members:
        data.append({
            "staff_id":staff_member.id,
            "name":staff_member.name,
            "email":staff_member.email,
            "phone":staff_member.phone,
            "active_assignments":staff_member.active_assignments,
            "status":staff_member.status
        })

    return jsonify({
        "message":"staff details fetched with success",
        "data":data
    }),200


#check done
@app.route("/api/admin/treks/<statuses>",methods=["GET"])
@jwt_required()
def get_all_treks_by_status(statuses):
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403

    valid_statuses = {
        "pending","approved","opened","closed","completed","started"
    }
    clean_statuses = statuses.strip()

    if clean_statuses == "all":
        treks = Treks.query.all()
    
    else:
        status_list = [s.strip() for s in statuses.split(",")]
        invalid = [s for s in status_list if s not in valid_statuses]

        if invalid:
            return jsonify({
                "message":"invalid status provided"
            }),400

        treks = Treks.query.filter(
            Treks.status.in_(status_list)
        ).all()

    if not treks:
        return jsonify({
            "message":"no trek found"
        }),404

    data = []
    for trek in treks:
        route = trek.route
        creator = trek.creator
        data.append({
            "trek_id":trek.id,
            "name":route.name,
            "location":route.location,
            "total_hours":route.total_hours,
            "difficulty":route.difficulty,
            "max_slots":trek.max_slots,
            "total_cost":trek.total_cost,
            "creator_name":creator.name,
            "creator_email":creator.email,
            "creator_phone":creator.phone,
            "status":trek.status
        })

    return jsonify({
        "message":"treks fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/admin/treks",methods=["PATCH"])
@jwt_required()
def make_edit_to_the_trek():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json()
    trek_id = data.get("trek_id")
    status = data.get("status")

    if not status:
        return jsonify({
            "message": "status is required"
        }), 400

    clean_status = status.strip()
    valid_statuses = {"pending", "approved", "opened", "closed", "completed", "started"}
    if clean_status not in valid_statuses:
        return jsonify({
            "message": f"Invalid status. Must be one of {list(valid_statuses)}"
        }),400
    
    try:
        trek = Treks.query.filter_by(id=int(trek_id)).first()
    except (ValueError, TypeError):
        return jsonify({
            "message": "Invalid trek_id format"
        }),400

    if not trek:
        return jsonify({
            "message": "trek not found"
        }),404
    
    if "max_slots" in data:
        try:
            trek.max_slots = int(data.get("max_slots"))
        except (ValueError, TypeError):
            return jsonify({ "message": "max_slots must be an integer" }),400
    
    if "total_cost" in data:
        try:
            trek.total_cost = float(data.get("total_cost"))
        except (ValueError, TypeError):
            return jsonify({ "message": "total_cost must be a float number" }),400
    
    if not data.get("status"):
        return jsonify({
            "message":"status is required"
        }),400

    # check if i even need this
    if clean_status == "closed":
        admin_id = int(get_jwt_identity())
        
        for booking in trek.bookings:
            booking.status = "cancelled"
            booking.payment_status = "refunded" if booking.payment_status == "paid" else "pending"
            
            notif = Notifications(
                recipient_id=booking.user_id,
                sender_id=admin_id,
                notif_type="CANCELLED_BOOKING",
                message="we are sorry to cancel the your trek booking, if you already paid, then the money will be refunded to you in 4-5 business days"
            )
            db.session.add(notif)
            
    trek.status = clean_status

    try:
        db.session.commit()
    except:
        db.session.rollback()
        return jsonify({
            "message": "An unexpected error occurred."
        }),500

    return jsonify({
        "message":"made edits to the trek with success"
    }),200


# check done
@app.route("/api/admin/trekkers",methods=["GET"])
@jwt_required()
def get_all_trekkers():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    trekkers = Users.query.filter_by(role="trekker").all()
    if not trekkers:
        return jsonify({
            "message":"no trekkers found"
        }),404

    data = []
    for trekker in trekkers:
        data.append({
            "trekker_id":trekker.id,
            "name":trekker.name,
            "email":trekker.email,
            "phone":trekker.phone,
            "status":trekker.status
        })

    return jsonify({
        "message":"trekker details fetched with success",
        "data":data
    }),200


# check done
@app.route("/api/admin/trekkers",methods=["PATCH"])
@jwt_required()
def update_status_of_trekkers():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    data = request.get_json() or {}
    trekker_id = data.get("trekker_id")
    status = data.get("status")

    if not status or trekker_id is None:
        return jsonify({
            "message": "status and trekker_id fields are required"
        }),400
    
    clean_status = status.strip()
    valid_statuses = {"active", "inactive", "blacklisted"}
    if clean_status not in valid_statuses:
        return jsonify({
            "message": "invalid status provided"
        }), 400

    try:
        trekker = Users.query.filter_by(id=int(trekker_id), role="trekker").first()
    except (ValueError, TypeError):
        return jsonify({
            "message": "Invalid trek_id format"
        }),400

    if not trekker:
        return jsonify({
            "message": "trekker not found"
        }), 404

    trekker.status = clean_status
    
    notif_type_suffix = clean_status.upper()
    notif = Notifications(
        recipient_id=trekker.id,
        sender_id=int(get_jwt_identity()),
        notif_type=f"STATUS_TO_{notif_type_suffix}",
        message=f"your status was changed to {clean_status}"
    )

    try:
        db.session.add(notif)
        db.session.commit()
    except Exception:
        db.session.rollback()
        return jsonify({
            "message": "an unexpected database error occurred."
        }),500
    
    return jsonify({
        "message":"status of trekker updated with success"
    }),200


#check done
@app.route("/api/admin/bookings/<int:trek_id>",methods=["GET"])
@jwt_required()
def get_all_bookings_with_trek_id(trek_id):
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin access required"
        }),403
    
    bookings = Bookings.query.filter_by(trek_id=trek_id).all()
    if  not bookings:
        return jsonify({
            "message":"no booking found"
        }),404

    data = []
    for booking in bookings:
        trekker = booking.user
        data.append({
            "booking_id":booking.id,
            "trek_id":booking.trek_id,
            "trekker_name":trekker.name,
            "trekker_email":trekker.email,
            "trekker_phone":trekker.phone,
            "booking_date":booking.booking_date,
            "booking_status":booking.status,
            "booking_payment_status":booking.payment_status
        })

    return jsonify({
        "message":"bookings fetched with success",
        "data":data
    }),200