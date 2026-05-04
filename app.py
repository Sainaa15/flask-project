from flask import Flask, render_template, request, redirect, url_for, flash, send_file
import sqlite3
import re
import os
from datetime import datetime
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

BASE_DIR = os.path.abspath(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "register.db")
EXPORT_PATH = os.path.join(BASE_DIR, "registered_people.xlsx")

EMAIL_EXAMPLE = "example@gmail.com"


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS register (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            firstname TEXT NOT NULL,
            surname TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


def is_valid_email(email):
    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
    return re.match(pattern, email) is not None


@app.route("/")
def home():
    return redirect(url_for("register"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        firstname = request.form.get("firstname", "").strip()
        surname = request.form.get("surname", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()

        if not firstname or not surname or not phone or not email:
            flash("Please fill in all fields.", "error")
            return render_template("register.html", email_example=EMAIL_EXAMPLE)

        if not is_valid_email(email):
            flash(f"Invalid email format. Example: {EMAIL_EXAMPLE}", "error")
            return render_template("register.html", email_example=EMAIL_EXAMPLE)

        conn = get_db_connection()
        conn.execute(
            "INSERT INTO register (firstname, surname, phone, email, created_at) VALUES (?, ?, ?, ?, ?)",
            (firstname, surname, phone, email, datetime.now().strftime("%Y-%m-%d %H:%M:%S")),
        )
        conn.commit()
        conn.close()

        flash("Registration completed successfully!", "success")
        return redirect(url_for("register"))

    return render_template("register.html", email_example=EMAIL_EXAMPLE)


@app.route("/admin")
def admin():
    conn = get_db_connection()
    users = conn.execute("SELECT * FROM register ORDER BY id DESC").fetchall()
    conn.close()
    return render_template("admin.html", users=users)


@app.route("/download-excel")
def download_excel():
    conn = get_db_connection()
    users = conn.execute("SELECT id, firstname, surname, phone, email, created_at FROM register ORDER BY id ASC").fetchall()
    conn.close()

    wb = Workbook()
    ws = wb.active
    ws.title = "Registered People"

    headers = ["ID", "First Name", "Surname", "Phone Number", "Email", "Registered At"]
    ws.append(headers)

    header_fill = PatternFill(start_color="1F2937", end_color="1F2937", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for user in users:
        ws.append([user["id"], user["firstname"], user["surname"], user["phone"], user["email"], user["created_at"]])

    column_widths = [8, 18, 18, 18, 28, 22]
    for index, width in enumerate(column_widths, start=1):
        ws.column_dimensions[chr(64 + index)].width = width

    wb.save(EXPORT_PATH)
    return send_file(EXPORT_PATH, as_attachment=True, download_name="registered_people.xlsx")


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=10000, debug=True)
