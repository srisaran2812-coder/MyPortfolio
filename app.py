
from flask import Flask, render_template_string, request, redirect
import sqlite3
import os

app = Flask(__name__)

# Vercel allows temporary writes in /tmp
DATABASE = "/tmp/portfolio.db"


def get_db():
    conn = sqlite3.connect(DATABASE)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT NOT NULL
        )
    """)

    conn.commit()
    return conn


@app.route('/')
def home():
    conn = get_db()

    projects = conn.execute(
        'SELECT * FROM projects'
    ).fetchall()

    conn.close()

    with open(
        os.path.join(app.root_path, 'index.html'),
        'r',
        encoding='utf-8'
    ) as file:
        html = file.read()

    return render_template_string(html, projects=projects)


@app.route('/add', methods=['POST'])
def add():
    name = request.form.get('name', '').strip()
    description = request.form.get('description', '').strip()

    if not name or not description:
        return redirect('/')

    conn = get_db()

    conn.execute(
        'INSERT INTO projects (name, description) VALUES (?, ?)',
        (name, description)
    )

    conn.commit()
    conn.close()

    return redirect('/')


@app.route('/style.css')
def css():
    with open(
        os.path.join(app.root_path, 'style.css'),
        'r',
        encoding='utf-8'
    ) as file:
        return file.read(), 200, {
            'Content-Type': 'text/css'
        }


@app.route('/script.js')
def js():
    with open(
        os.path.join(app.root_path, 'script.js'),
        'r',
        encoding='utf-8'
    ) as file:
        return file.read(), 200, {
            'Content-Type': 'application/javascript'
        }


if __name__ == '__main__':
    app.run(debug=True)
