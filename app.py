from flask import Flask, render_template, jsonify, request, session
import json
import os
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

# Load questions from JSON file
def load_questions():
    with open('questions.json', 'r', encoding='utf-8') as f:
        return json.load(f)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/exams')
def get_exams():
    questions = load_questions()
    exams = list(questions.keys())
    return jsonify(exams)

@app.route('/api/exam/<exam_id>')
def get_exam(exam_id):
    questions = load_questions()
    if exam_id in questions:
        return jsonify(questions[exam_id])
    return jsonify({'error': 'Exam not found'}), 404

@app.route('/api/check', methods=['POST'])
def check_answer():
    data = request.json
    questions = load_questions()
    exam_id = data.get('exam_id')
    question_index = data.get('question_index')
    selected_answer = data.get('selected_answer')
    
    if exam_id in questions:
        question = questions[exam_id][question_index]
        correct = question['correct_answer']
        is_correct = selected_answer == correct
        return jsonify({
            'correct': is_correct,
            'correct_answer': correct,
            'explanation': question['explanation']
        })
    return jsonify({'error': 'Invalid request'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
