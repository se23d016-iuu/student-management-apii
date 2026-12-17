
from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Azbayar", "age": 21},
    {"id": 2, "name": "Undrah", "age": 22},
    {"id": 3, "name": "Enhjin", "age": 20}
]

@app.route("/")
def home():
    return jsonify({
        "Өглөөний Мэдээ": "Сайн байна уу? Student Management API руу тавтай морилно уу!",
    })

@app.route("/health")
def health():
    return jsonify({"status": "OK"})

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json()

    if not data or "name" not in data or "age" not in data:
        return jsonify({"error": "Name and age are required"}), 400

    new_student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "name": data["name"],
        "age": data["age"]
    }

    students.append(new_student)

    return jsonify(new_student), 201

@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404

@app.route("/students/search/<string:name>", methods=["GET"])
def search_student(name):
    results = [
        student for student in students
        if name.lower() in student["name"].lower()
    ]

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
