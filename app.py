from flask import Flask, jsonify, request, send_from_directory
import psycopg
from db import get_conn                      # db.py: Neon PostgreSQL-ийн холболт

app = Flask(__name__)                        # static/ хавтас /static/... хаягаар үйлчлэгдэнэ

# Буцаах баганууд (бүх газар ижил дарааллаар)
COLUMNS = "id, name, age, student_code, major, email, created_at"


def to_json(row):
    """created_at (datetime)-ийг '2026-12-17T16:40:00+08:00' гэх мэт текст болгоно."""
    row["created_at"] = row["created_at"].isoformat()
    return row


@app.route("/")
def home():
    return jsonify({
        "Өглөөний Мэдээ": "Сайн байна уу? Student Management API руу тавтай морилно уу!",
    })


@app.route("/app")
def frontend():
    """Оюутнуудын жагсаалт харуулах веб хуудас (static/index.html)."""
    return send_from_directory(app.static_folder, "index.html")


@app.route("/health")
def health():
    with get_conn() as conn:
        conn.execute("SELECT 1")             # DB руу хамгийн энгийн query явуулж шалгана
    return jsonify({"status": "OK", "db": "connected"})


@app.route("/students", methods=["GET"])
def get_students():
    with get_conn() as conn:
        rows = conn.execute(f"SELECT {COLUMNS} FROM students ORDER BY id").fetchall()
    return jsonify([to_json(r) for r in rows])


@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True)     # JSON биш бол None буцаана

    if not data or "name" not in data or "age" not in data:
        return jsonify({"error": "Name and age are required"}), 400

    name = str(data["name"]).strip()
    try:
        age = int(data["age"])               # "21" гэж ирсэн ч тоо болгоно
    except (TypeError, ValueError):
        return jsonify({"error": "Age must be a number"}), 400
    if not name:
        return jsonify({"error": "Name is required"}), 400
    if not 15 <= age <= 100:
        return jsonify({"error": "Age must be between 15 and 100"}), 400

    # Заавал биш талбарууд: хоосон бол NULL болгоно
    optional = {k: (str(data.get(k)).strip() or None) if data.get(k) else None
                for k in ("student_code", "major", "email")}

    try:
        with get_conn() as conn:
            new_student = conn.execute(
                f"""INSERT INTO students (name, age, student_code, major, email)
                    VALUES (%s, %s, %s, %s, %s)
                    RETURNING {COLUMNS}""",        # %s = параметр: SQL injection-оос хамгаална
                (name, age, optional["student_code"], optional["major"], optional["email"]),
            ).fetchone()
    except psycopg.errors.UniqueViolation:   # оюутны код эсвэл имэйл давхардсан
        return jsonify({"error": "Student code or email already exists"}), 409

    return jsonify(to_json(new_student)), 201


@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    with get_conn() as conn:
        student = conn.execute(
            f"SELECT {COLUMNS} FROM students WHERE id = %s", (student_id,)
        ).fetchone()

    if student is None:
        return jsonify({"error": "Student not found"}), 404
    return jsonify(to_json(student))


@app.route("/students/search/<string:name>", methods=["GET"])
def search_student(name):
    with get_conn() as conn:
        rows = conn.execute(
            f"SELECT {COLUMNS} FROM students WHERE name ILIKE %s ORDER BY id",  # ILIKE: том жижиг үсэг ялгахгүй
            (f"%{name}%",),
        ).fetchall()
    return jsonify([to_json(r) for r in rows])


@app.errorhandler(psycopg.OperationalError)
def db_unavailable(err):
    """Өгөгдлийн сантай холбогдож чадахгүй үед (connection string буруу, интернэт тасарсан г.м.)."""
    app.logger.error("DB error: %s", err)
    return jsonify({"error": "Database unavailable"}), 503


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
