from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
import logging

app = Flask(__name__)
app.secret_key = 'super-secret-key-123'

# Database setup
def get_db():
    conn = sqlite3.connect('todo.db')
    conn.row_factory = sqlite3.Row
    return conn

# Create table automatically
def init_db():
    conn = get_db()
    conn.execute('''CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        description TEXT,
        duedate TEXT,
        priority TEXT DEFAULT 'Medium',
        status TEXT DEFAULT 'Pending'
    )''')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        title = request.form['title']
        description = request.form.get('description', '')
        duedate = request.form.get('duedate', '')
        priority = request.form.get('priority', 'Medium')
        
        conn = get_db()
        conn.execute('INSERT INTO tasks (title, description, duedate, priority) VALUES (?, ?, ?, ?)',
                     (title, description, duedate, priority))
        conn.commit()
        conn.close()
        flash('Task added!')
    
    conn = get_db()
    tasks = conn.execute('SELECT * FROM tasks ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('index.html', tasks=tasks)

@app.route('/delete/<int:id>')
def delete(id):
    conn = get_db()
    conn.execute('DELETE FROM tasks WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Task deleted!')
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
