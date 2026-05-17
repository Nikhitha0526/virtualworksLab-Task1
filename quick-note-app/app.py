from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DATABASE = 'notes.db'


# Create database table
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            content TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Home page
@app.route('/')
def index():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = cursor.fetchall()

    conn.close()

    return render_template('index.html', notes=notes)


# Add note
@app.route('/add_note', methods=['POST'])
def add_note():
    data = request.get_json()
    note = data.get('note')

    if note:
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()

        cursor.execute(
            "INSERT INTO notes (content) VALUES (?)",
            (note,)
        )

        conn.commit()
        conn.close()

        return jsonify({"message": "Note added successfully"}), 201

    return jsonify({"error": "Empty note"}), 400


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
