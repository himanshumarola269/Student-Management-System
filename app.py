from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from pathlib import Path

app = Flask(__name__)
app.secret_key = "change-this-secret-key"

BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "database.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def create_table():
    with get_db() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                course TEXT NOT NULL,
                phone TEXT NOT NULL
            )
        """)


@app.route("/")
def index():
    search = request.args.get("search", "").strip()
    with get_db() as conn:
        if search:
            pattern = f"%{search}%"
            students = conn.execute("""
                SELECT * FROM students
                WHERE name LIKE ? OR email LIKE ? OR course LIKE ?
                ORDER BY id DESC
            """, (pattern, pattern, pattern)).fetchall()
        else:
            students = conn.execute(
                "SELECT * FROM students ORDER BY id DESC"
            ).fetchall()

        total = conn.execute("SELECT COUNT(*) FROM students").fetchone()[0]

    return render_template(
        "index.html", students=students, total=total, search=search
    )


@app.route("/add", methods=["POST"])
def add_student():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip()
    course = request.form.get("course", "").strip()
    phone = request.form.get("phone", "").strip()

    if not all([name, email, course, phone]):
        flash("Please fill in every field.", "error")
        return redirect(url_for("index"))

    try:
        with get_db() as conn:
            conn.execute("""
                INSERT INTO students (name, email, course, phone)
                VALUES (?, ?, ?, ?)
            """, (name, email, course, phone))
        flash("Student added successfully.", "success")
    except sqlite3.IntegrityError:
        flash("That email address is already registered.", "error")

    return redirect(url_for("index"))


@app.route("/edit/<int:student_id>", methods=["GET", "POST"])
def edit_student(student_id):
    with get_db() as conn:
        student = conn.execute(
            "SELECT * FROM students WHERE id = ?", (student_id,)
        ).fetchone()

        if student is None:
            flash("Student not found.", "error")
            return redirect(url_for("index"))

        if request.method == "POST":
            name = request.form.get("name", "").strip()
            email = request.form.get("email", "").strip()
            course = request.form.get("course", "").strip()
            phone = request.form.get("phone", "").strip()

            if not all([name, email, course, phone]):
                flash("Please fill in every field.", "error")
                return render_template("edit.html", student=student)

            try:
                conn.execute("""
                    UPDATE students
                    SET name = ?, email = ?, course = ?, phone = ?
                    WHERE id = ?
                """, (name, email, course, phone, student_id))
                flash("Student updated successfully.", "success")
                return redirect(url_for("index"))
            except sqlite3.IntegrityError:
                flash("That email address is already used by another student.", "error")

    return render_template("edit.html", student=student)


@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with get_db() as conn:
        conn.execute("DELETE FROM students WHERE id = ?", (student_id,))
    flash("Student deleted successfully.", "success")
    return redirect(url_for("index"))

create_table()
if __name__ == "__main__":
    create_table()
    app.run(debug=True)
