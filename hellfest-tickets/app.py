from flask import Flask, render_template, request, redirect, url_for, abort
import qrcode
import os
from urllib.parse import quote

app = Flask(__name__)

# Base de données simulée
users = {
    "martin": {"password": "azerty123", "name": "Luc Martin", "tickets": [1]},
    "durand": {"password": "qwerty456", "name": "Sophie Durand", "tickets": [2]},
    "leroy": {"password": "motdepasse", "name": "Thomas Leroy", "tickets": [3]},
    "bernard": {"password": "securepass", "name": "Camille Bernard", "tickets": [4]},
}

tickets = {
    1: {"id": 1, "name": "Luc Martin", "qrcode": "luc_martin.png", "type": "Pass 3 jours"},
    2: {"id": 2, "name": "Sophie Durand", "qrcode": "sophie_durand.png", "type": "Pass VIP"},
    3: {"id": 3, "name": "Thomas Leroy", "qrcode": "thomas_leroy.png", "type": "Pass 1 jour"},
    4: {"id": 4, "name": "Camille Bernard", "qrcode": "camille_bernard.png", "type": "Pass 3 jours + camping"},
}

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/login", methods=["POST"])
def login():
    username = request.form["username"]
    password = request.form["password"]
    if username in users and users[username]["password"] == password:
        return redirect(url_for("dashboard", username=username))

    return "Identifiants incorrects", 401

@app.route("/dashboard/<username>")
def dashboard(username):
    if username not in users:
        abort(403)
    user = users[username]
    return render_template("dashboard.html", user=user, tickets=tickets)


# Route vulnérable à l'IDOR
@app.route("/ticket/<int:ticket_id>")
def ticket(ticket_id):
    if ticket_id not in tickets:
        abort(404)
    ticket = tickets[ticket_id]
    return render_template("ticket.html", ticket=ticket, users=users, get_username_by_name=get_username_by_name)


def get_username_by_name(name):
    for username, user in users.items():
        if user["name"].lower() == name.lower():
            return username
    return None


def generate_qr_code(data, filename):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(f"static/{filename}")


if __name__ == "__main__":
    # Génération des QR Codes au démarrage
    for ticket in tickets.values():
        qr_data = f"HellFest 2026 - {ticket['name']} - {ticket['type']}"
        qr_filename = ticket["qrcode"]
        generate_qr_code(qr_data, qr_filename)
    app.run(host="0.0.0.0", port=5000, debug=True)

