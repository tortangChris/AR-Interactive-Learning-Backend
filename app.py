from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)  # para ma-access ng React frontend

# Sample route
@app.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Welcome to Interactive Learning Backend!"})

# Example CRUD endpoint for lessons
lessons = [
    {"id": 1, "title": "Introduction to Data Structure & Algorithms", "description": "Learn DSA basics."},
    {"id": 2, "title": "Leaning DSA using AR", "description": "How AR helps students."}
]

@app.route("/lessons", methods=["GET"])
def get_lessons():
    return jsonify(lessons)

@app.route("/lessons", methods=["POST"])
def add_lesson():
    new_lesson = request.json
    new_lesson["id"] = len(lessons) + 1
    lessons.append(new_lesson)
    return jsonify(new_lesson), 201

@app.route("/lessons/<int:lesson_id>", methods=["PUT"])
def update_lesson(lesson_id):
    for lesson in lessons:
        if lesson["id"] == lesson_id:
            lesson.update(request.json)
            return jsonify(lesson)
    return jsonify({"error": "Lesson not found"}), 404

@app.route("/lessons/<int:lesson_id>", methods=["DELETE"])
def delete_lesson(lesson_id):
    global lessons
    lessons = [lesson for lesson in lessons if lesson["id"] != lesson_id]
    return jsonify({"message": "Lesson deleted"}), 200

if __name__ == "__main__":
    app.run(debug=True)
