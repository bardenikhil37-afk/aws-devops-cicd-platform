import os
import sqlite3

from flask import Flask, flash, redirect, render_template, request, url_for


def create_app(test_config=None):
    app = Flask(__name__)

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "local-development-key"),
        DATABASE=os.path.join(app.instance_path, "employees.db")
    )

    if test_config:
        app.config.update(test_config)

    os.makedirs(app.instance_path, exist_ok=True)

    def get_db():
        connection = sqlite3.connect(app.config["DATABASE"])
        connection.row_factory = sqlite3.Row
        return connection

    def init_db():
        with get_db() as db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT NOT NULL UNIQUE,
                    department TEXT NOT NULL
                )
            """)

    init_db()

    @app.route("/")
    def index():
        with get_db() as db:
            employees = db.execute(
                "SELECT * FROM employees ORDER BY id DESC"
            ).fetchall()

        return render_template("index.html", employees=employees)

    @app.route("/add", methods=["GET", "POST"])
    def add_employee():
        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            department = request.form.get("department", "").strip()

            if not all([name, email, department]):
                flash("All fields are required.", "error")
                return render_template("form.html", employee=None)

            try:
                with get_db() as db:
                    db.execute(
                        """INSERT INTO employees
                           (name, email, department)
                           VALUES (?, ?, ?)""",
                        (name, email, department)
                    )
                flash("Employee added successfully!", "success")
                return redirect(url_for("index"))

            except sqlite3.IntegrityError:
                flash("This email already exists.", "error")

        return render_template("form.html", employee=None)

    @app.route("/edit/<int:employee_id>", methods=["GET", "POST"])
    def edit_employee(employee_id):
        with get_db() as db:
            employee = db.execute(
                "SELECT * FROM employees WHERE id = ?",
                (employee_id,)
            ).fetchone()

            if employee is None:
                flash("Employee not found.", "error")
                return redirect(url_for("index"))

            if request.method == "POST":
                name = request.form.get("name", "").strip()
                email = request.form.get("email", "").strip()
                department = request.form.get("department", "").strip()

                if not all([name, email, department]):
                    flash("All fields are required.", "error")
                    return render_template(
                        "form.html", employee=employee
                    )

                try:
                    db.execute(
                        """UPDATE employees
                           SET name = ?, email = ?, department = ?
                           WHERE id = ?""",
                        (name, email, department, employee_id)
                    )
                    flash("Employee updated successfully!", "success")
                    return redirect(url_for("index"))

                except sqlite3.IntegrityError:
                    flash("This email already exists.", "error")

        return render_template("form.html", employee=employee)

    @app.route("/delete/<int:employee_id>", methods=["POST"])
    def delete_employee(employee_id):
        with get_db() as db:
            db.execute(
                "DELETE FROM employees WHERE id = ?",
                (employee_id,)
            )

        flash("Employee deleted successfully!", "success")
        return redirect(url_for("index"))

    @app.route("/health")
    def health():
        return {"status": "healthy"}, 200

    return app
