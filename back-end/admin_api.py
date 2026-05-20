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
        total_hours = data.get("total_hours"),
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
    
    if data.get("total_hours"):
        trek_route.total_hours = data.get("total_hours")
    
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


@app.route("/api/admin/assign-treks",methods=["POST"])
@jwt_required()
def assign_treks():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin role required"
        }),403
    
    data = request.get_json()
    
    assign_trek = AssignedTreks.query.filter_by(staff_id=int(data.get("staff_id")),
                                                route_id=int(data.get("route_id"))).first()
    if assign_trek:
        return jsonify({
            "message":"trek already assigned to the staff"
        }),409

    staff = Users.query.filter_by(id=int(data.get("staff_id")),
                                  role="staff").first()
    if not staff:
        return jsonify({
            "message":"staff not found"
        }),404

    assign_trek = AssignedTreks(
        staff_id = int(data.get("staff_id")),
        route_id = int(data.get("route_id"))
    )

    staff.active_assignments += 1

    notif = Notifications(
        recipient_id = int(get_jwt_identity()),
        notif_type = "TREK_ASSIGNED",
        message="trek was assigned succesfully"
    )

    try:
        db.session.add(assign_trek)
        db.session.add(notif)
        db.session.commit()
    except:
        db.session.rollback()
    
    return jsonify({
        "message":"trek assigned with success to staff"
    }),201
    

@app.route("/api/admin/trek-routes",methods=["GET"])
@jwt_required()
def get_all_trek_routes():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin role required"
        }),403

    trek_routes = TrekRoutes.query.filter_by(status="active").all()
    if len(trek_routes) == 0:
        return jsonify({
            "message":"no trek found"
        }),404
    
    data = []
    for trek_route in trek_routes:
        assigned_treks = AssignedTreks.query.filter_by(route_id=trek_route.id).all()
        data.append({
            "route_id":trek_route.id,
            "name":trek_route.name,
            "location":trek_route.location,
            "total_hours":trek_route.total_hours,
            "total_kms":trek_route.total_kms,
            "description":trek_route.description,
            "difficulty":trek_route.difficulty,
            "typical_staff_required":trek_route.typical_staff_required,
            "assigned_to":len(assigned_treks)
        })
    
    return jsonify({
        "message":"trek routes fetched with success",
        "data":data
    }),200


@app.route("/api/admin/staff",methods=["GET"])
@jwt_required()
def get_all_staff_members():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin role required"
        }),403

    staff_members = Users.query.filter_by(status="active",role="staff").all()
    if len(staff_members) == 0:
        return jsonify({
            "message":"no staff found"
        }),404
    
    data = []

    for staff_member in staff_members:
        data.append({
            "staff_id":staff_member.id,
            "name":staff_member.id,
            "email":staff_member.email,
            "phone":staff_member.phone,
            "active_assignments":staff_member.active_assignments
        })

    return jsonify({
        "message":"staff details fetched with success",
        "data":data
    }),200



@app.route("/api/admin/treks/<status>",methods=["GET"])
@jwt_required()
def get_all_treks_by_status(status):
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin role required"
        }),403


    if status == "all":
        treks = Treks.query.all()
    
    elif status == "pending":
        treks = Treks.query.filter_by(status="pending").all()
    
    elif status == "approved":
        treks = Treks.query.filter_by(status="approved").all()
    
    elif status == "opened":
        treks = Treks.query.filter_by(status="opened").all()
    
    elif status == "closed":
        treks = Treks.query.filter_by(status="closed").all()
    
    elif status == "completed":
        treks = Treks.query.filter_by(status="completed").all()
    
    else:
        return jsonify({
            "message":"invalid status provided"
        }),400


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
            "creator_phone":creator.phone
        })

    return jsonify({
        "message":"treks fetched with success",
        "data":data
    }),200


@app.route("/api/admin/treks",methods=["PATCH"])
@jwt_required()
def make_edit_to_the_trek():
    if get_jwt().get("role") != "admin":
        return jsonify({
            "message":"admin role required"
        }),403
    
    data = request.get_json()

    trek = Treks.query.filter_by(id=int(data.get("trek_id"))).first()
    if not trek:
        return jsonify({
            "message":"trek not found"
        }),404
    
    if data.get("max_slots"):
        trek.max_slots = int(data.get("max_slots"))
    
    if data.get("total_cost"):
        trek.total_cost = float(data.get("total_cost"))
    
    if not data.get("status"):
        return jsonify({
            "message":"status is required"
        }),400

    trek.status = data.get("status")

    try:
        db.session.commit()
    except:
        db.session.rollback()

    return jsonify({
        "message":"made edits to the trek with success"
    }),200
