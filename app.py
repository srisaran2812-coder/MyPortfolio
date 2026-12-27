from flask import Flask, render_template_string, request, redirect
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    conn = sqlite3.connect('database.db')
    projects = conn.execute('SELECT * FROM projects').fetchall()
    conn.close()

    with open('index.html', 'r', encoding='utf-8') as file:
        html = file.read()

    return render_template_string(html, projects=projects)

@app.route('/add', methods=['POST'])
def add():
    name = request.form['name']
    description = request.form['description']

    conn = sqlite3.connect('database.db')
    conn.execute(
        'INSERT INTO projects (name, description) VALUES (?, ?)',
        (name, description)
    )
    conn.commit()
    conn.close()

    return redirect('/')

@app.route('/style.css')
def css():
    with open('style.css', 'r') as file:
        return file.read(), 200, {'Content-Type': 'text/css'}

@app.route('/script.js')
def js():
    with open('script.js', 'r') as file:
        return file.read(), 200, {'Content-Type': 'application/javascript'}

if __name__ == '__main__':
    app.run(debug=True)