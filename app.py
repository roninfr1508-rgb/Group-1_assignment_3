from flask import Flask, jsonify
from data_handler import load_students
#приложения Flask
app = Flask(__name__)
#task 1
@app.route('/', methods=['GET'])
def welcome():
    return jsonify({
        "message": "Records API",
        "version": "1.0",
        "author": "Group-1"
    })

#task 2 GET /students(для запуска http://127.0.0.1:5000/students)
@app.route('/students', methods=['GET'])
def get_all_students():
    students = load_students()
    return jsonify(students), 200
#Поиск по id(для запуска http://127.0.0.1:5000/students/1)
@app.route('/students/<int:student_id>', methods=['GET'])
def get_student_by_id(student_id):
    students = load_students()
    student = next((s for s in students if s['id'] == student_id), None)

    if student:
        return jsonify(student), 200  # Успех [cite: 51]

    return jsonify({"error": f"Student with id {student_id} not found"}), 404
#Запуск(должен быть в конце)
if __name__ == '__main__':
    app.run(debug=True, port=5000)

