import os
import mysql.connector
from dotenv import load_dotenv
load_dotenv()
import re
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# MySQL Database Connection
def get_db_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/dashboard")
def dashboard():

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM tickets")
        total_tickets = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM tickets WHERE status = 'Open'")
        open_tickets = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM tickets WHERE status = 'In Progress'")
        in_progress_tickets = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM tickets WHERE status = 'Resolved'")
        resolved_tickets = cursor.fetchone()[0]

        cursor.close()
        connection.close()

        return render_template(
            "dashboard.html",
            total_tickets=total_tickets,
            open_tickets=open_tickets,
            in_progress_tickets=in_progress_tickets,
            resolved_tickets=resolved_tickets
        )

    except mysql.connector.Error as error:
        return f"Database error: {error}", 500


@app.route("/tickets")
def view_tickets():

    search = request.args.get("search", "").strip()

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        if search:
            if search.isdigit():
                query = """
                SELECT * FROM tickets
                WHERE ticket_id = %s OR email LIKE %s
                ORDER BY created_at DESC
                """
                cursor.execute(query, (search, f"%{search}%"))
            else:
                query = """
                SELECT * FROM tickets
                WHERE email LIKE %s
                ORDER BY created_at DESC
                """
                cursor.execute(query, (f"%{search}%",))
        else:
            cursor.execute(
                "SELECT * FROM tickets ORDER BY created_at DESC"
            )

        tickets = cursor.fetchall()

        cursor.close()
        connection.close()

        return render_template(
            "tickets.html",
            tickets=tickets,
            search=search
        )

    except mysql.connector.Error as error:
        return f"Database error: {error}", 500


@app.route("/ticket/<int:ticket_id>")
def ticket_details(ticket_id):

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "SELECT * FROM tickets WHERE ticket_id = %s"
        cursor.execute(query, (ticket_id,))

        ticket = cursor.fetchone()

        cursor.close()
        connection.close()

        if ticket is None:
            return "Ticket not found", 404

        return render_template(
            "ticket_details.html",
            ticket=ticket
        )

    except mysql.connector.Error as error:
        return f"Database error: {error}", 500


@app.route("/update_status/<int:ticket_id>", methods=["POST"])
def update_status(ticket_id):

    new_status = request.form["status"]

    allowed_statuses = ["Open", "In Progress", "Resolved"]

    if new_status not in allowed_statuses:
        return "Invalid status", 400

    try:
        connection = get_db_connection()
        cursor = connection.cursor()

        query = "UPDATE tickets SET status = %s WHERE ticket_id = %s"
        cursor.execute(query, (new_status, ticket_id))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect(url_for("view_tickets"))

    except mysql.connector.Error as error:
        return f"Database error: {error}", 500




@app.route("/ticket", methods=["GET", "POST"])
def raise_ticket():

    if request.method == "POST":

        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        category = request.form.get("category", "").strip()
        description = request.form.get("description", "").strip()

        allowed_categories = ["Hardware", "Software", "Network", "Other"]

        # Form validation
        if not name or len(name) < 2 or len(name) > 100:
            return "Invalid name", 400

        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
            return "Invalid email address", 400

        if len(email) > 150:
            return "Email address is too long", 400

        if category not in allowed_categories:
            return "Invalid category", 400

        if len(description) < 10:
            return "Description must contain at least 10 characters", 400

        # Insert ticket into MySQL
        try:
            connection = get_db_connection()
            cursor = connection.cursor()

            query = """
            INSERT INTO tickets (name, email, category, description)
            VALUES (%s, %s, %s, %s)
            """

            values = (name, email, category, description)

            cursor.execute(query, values)
            connection.commit()

            ticket_id = cursor.lastrowid

            cursor.close()
            connection.close()

            return redirect(url_for("ticket_success", ticket_id=ticket_id))

        except mysql.connector.Error as error:
            return f"Database error: {error}", 500

    return render_template("ticket.html")



@app.route("/ticket/success/<int:ticket_id>")
def ticket_success(ticket_id):
    return f"Ticket submitted successfully! Your Ticket ID is {ticket_id}"


if __name__ == "__main__":
    app.run(debug=True)
