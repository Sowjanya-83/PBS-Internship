from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {
        "id": 1,
        "name": "Sowjanya",
        "course": "MCA",
        "marks": 85
    }
]

@app.route('/students', methods=['GET'])
def get_students():
    return jsonify(students), 200


@app.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()

    students.append(data)

    return jsonify({
        "message": "Student added successfully"
    }), 201


if __name__ == '__main__':
    app.run(debug=True)