from celery_worker import celery_app
from email import encoders
from email.mime.base import MIMEBase
from email.mime.multipart import MIMEMultipart 
from email.mime.text import MIMEText
import smtplib 
from models import db, Treks, TrekRoutes, Bookings, Users
import csv
from datetime import datetime, UTC
from sqlalchemy import func
import os



SERVER_SMTP_HOST = 'localhost'
SERVER_SMTP_PORT = 1025
SENDER_ADDRESS='system@mail.com'
SENDER_PASSWORD=''

def send_email(to_address, subject, message,
               content="text", attachment=None):

    msg = MIMEMultipart()
    msg["To"] = to_address
    msg["From"] = SENDER_ADDRESS
    msg["Subject"] = subject

    if content == "html":
        msg.attach(MIMEText(message, "html"))
    else:
        msg.attach(MIMEText(message, "plain"))

    if attachment and os.path.exists(attachment):

        with open(attachment, "rb") as f:
            part = MIMEBase("application", "octet-stream")
            part.set_payload(f.read())

        encoders.encode_base64(part)

        part.add_header(
            "Content-Disposition",
            f'attachment; filename="{os.path.basename(attachment)}"'
        )

        msg.attach(part)

    smtp = smtplib.SMTP(
        host=SERVER_SMTP_HOST,
        port=SERVER_SMTP_PORT
    )

    smtp.send_message(msg)
    smtp.quit()

    return True


@celery_app.task
def generate_monthly_report():
    total_routes = TrekRoutes.query.count()

    total_treks = Treks.query.count()

    total_trekkers = Users.query.filter_by(role="trekker").count()

    active_staff = Users.query.filter_by(
        role="staff",
        status="active"
    ).count()

    total_bookings = Bookings.query.count()

    completed_treks = Treks.query.filter_by(
        status="completed"
    ).count()

    cancelled_bookings = Bookings.query.filter_by(
        status="cancelled"
    ).count()

    unique_users_participated = db.session.query(
        Bookings.user_id
    ).distinct().count()

    total_revenue = sum(
        booking.trek.total_cost
        for booking in Bookings.query.filter_by(
            payment_status="paid"
        ).all()
    )

    occupancy_rates = []

    for trek in Treks.query.all():

        booked_slots = trek.max_slots - trek.available_slots

        if trek.max_slots > 0:
            occupancy_rates.append(
                (booked_slots / trek.max_slots) * 100
            )

    avg_occupancy = round(
        sum(occupancy_rates) / len(occupancy_rates),
        2
    ) if occupancy_rates else 0


    popular_treks = (
        db.session.query(
            TrekRoutes.name,
            TrekRoutes.location,
            func.count(Bookings.id).label("participants")
        )
        .join(Treks, Treks.route_id == TrekRoutes.id)
        .join(Bookings, Bookings.trek_id == Treks.id)
        .group_by(TrekRoutes.id)
        .order_by(func.count(Bookings.id).desc())
        .all()
    )

    filename = "admin_trekking_report.csv"

    with open(filename, "w", newline="", encoding="utf-8") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(["TREKKING PLATFORM REPORT"])
        writer.writerow([])

        writer.writerow(["Metric", "Value"])
        writer.writerow(["Total Trek Routes", total_routes])
        writer.writerow(["Number of Treks Conducted", total_treks])
        writer.writerow(["Number of Users Participated", unique_users_participated])
        writer.writerow(["Total Trekkers", total_trekkers])
        writer.writerow(["Active Staff", active_staff])
        writer.writerow(["Total Bookings", total_bookings])
        writer.writerow(["Completed Treks", completed_treks])
        writer.writerow(["Cancelled Bookings", cancelled_bookings])
        writer.writerow(["Total Revenue", round(total_revenue, 2)])
        writer.writerow(["Average Occupancy (%)", avg_occupancy])

        writer.writerow([])
        writer.writerow([])

        writer.writerow(["POPULAR TREKS"])
        writer.writerow([])

        writer.writerow([
            "Trek Name",
            "Location",
            "Participants"
        ])

        for trek in popular_treks:
            writer.writerow([
                trek.name,
                trek.location,
                trek.participants
            ])

    return filename


@celery_app.task
def send_monthly_report():

    admin = Users.query.filter_by(role="admin").first()

    if not admin:
        return "Admin not found"

    report_file = generate_monthly_report()

    send_email(
        admin.email,
        "Monthly Trekking Report",
        "Please find the monthly report attached.",
        attachment=report_file
    )

    return "Monthly report sent"


@celery_app.task
def send_daily_reminder():

    now = datetime.now(UTC)

    upcoming_bookings = (
        Bookings.query
        .join(Treks, Bookings.trek_id == Treks.id)
        .filter(
            Treks.start_date > now,
            Bookings.status == "booked"
        )
        .all()
    )

    reminders_sent = 0

    for booking in upcoming_bookings:

        user = booking.user
        trek = booking.trek
        route = trek.route

        message = f"""
Hello {user.name},

This is a reminder about your upcoming trek.

Trek: {route.name}
Location: {route.location}
Start Date: {trek.start_date}
End Date: {trek.end_date}

Please make sure you are prepared and arrive on time.

Happy Trekking!
"""

        send_email(
            user.email,
            "Upcoming Trek Reminder",
            message
        )

        reminders_sent += 1

    return f"Sent {reminders_sent} reminders"


@celery_app.task
def export_booking_data(user_id):

    user = Users.query.get(user_id)

    if not user:
        return "User not found"

    bookings = (
        Bookings.query
        .filter_by(user_id=user_id)
        .join(Treks)
        .all()
    )

    filename = f"bookings_{user.id}.csv"

    with open(filename, "w", newline="", encoding="utf-8") as csvfile:

        writer = csv.writer(csvfile)

        writer.writerow(["TREKKER BOOKING HISTORY"])
        writer.writerow([])

        writer.writerow(["Name", user.name])
        writer.writerow(["Email", user.email])
        writer.writerow(["Total Bookings", len(bookings)])

        writer.writerow([])
        writer.writerow([])

        writer.writerow([
            "Booking ID",
            "Trek Name",
            "Location",
            "Difficulty",
            "Distance (Kms)",
            "Booking Date",
            "Start Date",
            "End Date",
            "Booking Status",
            "Payment Status",
            "Cost"
        ])

        total_spent = 0

        for booking in bookings:

            trek = booking.trek
            route = trek.route

            if booking.payment_status == "paid":
                total_spent += trek.total_cost

            writer.writerow([
                booking.id,
                route.name,
                route.location,
                route.difficulty,
                route.total_kms,
                booking.booking_date,
                trek.start_date,
                trek.end_date,
                booking.status,
                booking.payment_status,
                trek.total_cost
            ])

        writer.writerow([])
        writer.writerow(["Total Amount Paid", total_spent])

    send_email(
        user.email,
        "Your Trek Booking Export",
        "Please find your booking history attached.",
        attachment=filename
    )

    return f"Export sent to {user.email}"

    