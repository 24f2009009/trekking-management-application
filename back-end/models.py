from flask_sqlalchemy import SQLAlchemy
from datetime import datetime,UTC


db = SQLAlchemy()


class Users(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)
    email = db.Column(db.String, unique=True, nullable=False)
    phone = db.Column(db.String, unique=True, nullable=False)
    password = db.Column(db.String, nullable=False)
    active_assignments = db.Column(db.Integer, nullable=False, default=0)
    #make change to the route if not already that acitve assignment means number of routes assigned by the admin to an employee
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))
    status = db.Column(db.Enum("active","inactive","blacklisted"), default="active")
    role = db.Column(db.Enum("trekker","admin","staff"),nullable=False)


class TrekRoutes(db.Model):
    __tablename__ = "trekroutes"
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    location = db.Column(db.String, nullable=False)
    total_hours = db.Column(db.Float, nullable=False)
    total_kms = db.Column(db.Float, nullable=False)
    description = db.Column(db.String, nullable=False)
    difficulty  = db.Column(db.Enum("easy","moderate","hard"), nullable=False)
    typical_staff_required = db.Column(db.Integer, nullable=False, default=1)
    #make changes to the routes that require typical staff required such that can safely remove the column
    status = db.Column(db.Enum("active","inactive"),default="active")

    treks = db.relationship("Treks",backref="route",lazy=True)


class Treks(db.Model):
    __tablename__ = "treks"
    id = db.Column(db.Integer, primary_key=True)
    route_id = db.Column(db.Integer, db.ForeignKey("trekroutes.id"), nullable=False)
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    start_date = db.Column(db.DateTime, nullable=False)
    end_date = db.Column(db.DateTime, nullable=False)
    max_slots = db.Column(db.Integer, nullable=False)
    available_slots = db.Column(db.Integer, nullable=False)
    total_cost = db.Column(db.Float, nullable=False)
    status = db.Column(db.Enum("pending","approved","opened","closed","completed","started"), default="pending", nullable=False)

    creator = db.relationship("Users", foreign_keys=[created_by], backref="created_treks")


class AssignedTreks(db.Model):
    __tablename__ = "assignedtreks"
    id = db.Column(db.Integer, primary_key=True)
    staff_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    route_id = db.Column(db.Integer, db.ForeignKey("trekroutes.id"), nullable=False)
    assigned_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))

    route = db.relationship("TrekRoutes",backref="assignedtreks",lazy=True)
    staff = db.relationship("Users",backref="assignedtreks",lazy=True)

class Bookings(db.Model):
    __tablename__ = "bookings"
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    trek_id = db.Column(db.Integer, db.ForeignKey("treks.id"), nullable=False)
    booking_date = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))
    updated_at = db.Column(db.DateTime, nullable=False, onupdate=lambda: datetime.now(UTC), default=lambda: datetime.now(UTC))
    status = db.Column(db.Enum("booked","cancelled","completed"), default="booked")
    payment_status = db.Column(db.Enum("pending", "paid", "refunded"),default="pending")

    user = db.relationship("Users",backref="bookings",lazy=True)
    trek = db.relationship("Treks",backref="bookings",lazy=True)


class Notifications(db.Model):
    __tablename__ = "notifications"
    id = db.Column(db.Integer, primary_key=True)
    recipient_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    sender_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    notif_type = db.Column(db.String)
    message = db.Column(db.String, nullable=False)
    is_read = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, nullable=False, default=lambda: datetime.now(UTC))

    recipient = db.relationship("Users",backref="received_notifications",lazy=True,foreign_keys=[recipient_id])
    sender = db.relationship("Users",backref="sent_notifications",lazy=True,foreign_keys=[sender_id])



