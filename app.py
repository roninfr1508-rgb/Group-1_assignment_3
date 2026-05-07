from flask import Flask, jsonify, request
from data_handler import load_students, save_students, DATA_FILE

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

#task 3
@app.route('/students', methods=['POST'])
def add_student():
    new_student = request.get_json() # Получаем данные из тела запроса
    students = load_students()
# Проверка полей
    required_fields = ['name', 'age', 'group', 'gpa']
    for field in required_fields:
        if field not in DATA_FILE:
            return jsonify({"error": f"Missing field: {field}"}), 400
# дает ид автоматом
    if not students:
        new_id = 1
    else:
        new_id = max(s['id'] for s in students) + 1

    # Проверка ID
    if any(s['id'] == new_student.get('id') for s in students):
        return jsonify({"error": "Student with this ID already exists"}), 400

    #проверка возраста должен быть от 15 до 35 лет
    age = new_student.get('age')
    if not (isinstance(age, int) and 15 <= age <= 35):
        return jsonify({"error": "Age must be an integer between 15 and 35"}), 400

    # Проверка GPA (0.0-4.0)
    gpa = new_student.get('gpa')
    if not (isinstance(gpa, (int, float)) and 0.0 <= gpa <= 4.0):
        return jsonify({"error": "GPA must be between 0.0 and 4.0"}), 400

    students.append(new_student)
    save_students(students)

    return jsonify(new_student), 201
#Запуск(должен быть в конце)
if __name__ == '__main__':
    app.run(debug=True, port=5000)

