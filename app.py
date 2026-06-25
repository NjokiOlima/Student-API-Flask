from flask import Flask, jsonify, request

app = Flask(__name__)

students = []
current_id = 1

@app.route ('/')
def home ():
    return "API is running"

@app.route ('/students', methods = ['GET'])
def get_students():
    return jsonify(students)

@app.route ('/students', methods = ['POST'])
def add_students():
    global current_id

    data = request.get_json()
    data['id'] = current_id

    students.append(data)
    current_id += 1
    return jsonify (data), 201

if __name__ == '__main__':
    app.run(debug=True)
