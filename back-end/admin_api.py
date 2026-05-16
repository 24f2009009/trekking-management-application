from flask import jsonify
from app import app


@app.route("/admin",methods=["GET"])
def admin_home():
    return jsonify({
        "message":"admin page live"
    })