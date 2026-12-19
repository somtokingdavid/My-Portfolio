# MEDIREMIND - A BLOVA TECH Product
# Founder: Somto Kingdavid
# Email: somtokingdavid4@gmail.com | Phone: 09065932818

from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime, timedelta

app = Flask(__name__)
FILE = "medicines.json"

def load_meds():
    if os.path.exists(FILE):
        try:
            with open(FILE, "r") as f:
                return json.load(f)
        except Exception:
            return []
    return []

def save_meds(meds):
    with open(FILE, "w") as f:
        json.dump(meds, f, indent=2)

@app.route("/")
def home():
    meds = load_meds()
    upcoming = meds[0] if meds else None
    return render_template("index.html", upcoming=upcoming, medicines=meds)

@app.route("/my-medicines")
def my_medicines():
    return render_template("my-medicines.html", medicines=load_meds())

@app.route("/add-medicine")
def add_medicine_page():
    return render_template("add-medicine.html")

@app.route("/customer-service")
def customer_service():
    return render_template("customer-service.html")

@app.route("/api/meds", methods=["GET"])
def get_meds():
    return jsonify(load_meds())

@app.route("/api/meds", methods=["POST"])
def add_med():
    meds = load_meds()
    data = request.get_json()
    if not data or not data.get("name") or not data.get("dose") or not data.get("time")  :
        return jsonify({"error": "All fields are required"}), 400
    try:
        datetime.strptime(data["time"], "%H:%M")
    except ValueError:
        return jsonify({"error": "Time must be in the format 09:00"}), 400
    meds.append({
        "name": data["name"].strip(),
        "dose": data["dose"].strip(),
        "time": data["time"],
        "when": data.get("when", "Every Day"),
        "taken": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_meds(meds)
    return jsonify({"success": True})

@app.route("/api/meds/<int:index>", methods=["DELETE"])
def delete_med(index):
    meds = load_meds()
    if 0 <= index < len(meds):
        meds.pop(index)
        save_meds(meds)
        return jsonify({"success": True})
    return jsonify({"error": "Medicine not found"}), 404

@app.route("/api/meds/<int:index>/taken", methods=["POST"])
def mark_taken(index):
    meds = load_meds()
    if 0 <= index < len(meds):
        meds[index]["taken"] = True
        meds[index]["taken_at"] = datetime.now().strftime("%H:%M")
        save_meds(meds)
        return jsonify({"success": True})
    return jsonify({"error": "Medicine not found"}), 404

@app.route("/api/meds/<int:index>/snooze", methods=["POST"])
def snooze_med(index):
    meds = load_meds()
    if 0 <= index < len(meds):
        try:
            current_time = datetime.strptime(meds[index]["time"], "%H:%M")
            new_time = current_time + timedelta(minutes=10)
            meds[index]["time"] = new_time.strftime("%H:%M")
        except ValueError:
            pass
        save_meds(meds)
        return jsonify({"success": True})
    return jsonify({"error": "Medicine not found"}), 404

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)