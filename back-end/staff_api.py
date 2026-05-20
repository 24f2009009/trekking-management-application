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

