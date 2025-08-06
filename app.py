from flask import Flask, render_template, request, redirect, session
import sqlite3

app = Flask(__name__)
app.secret_key = 'clave-secreta'

def get_db_connection():
    conn = sqlite3.connect('data/database.db')
    conn.row_factory = sqlite3.Row
    return conn

with get_db_connection() as conn:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        );
    ''')
    conn.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        );
    ''')
    conn.execute("INSERT OR IGNORE INTO users (username, password) VALUES ('admin', '123')")
    conn.commit()

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form['username']
        clave = request.form['password']
        conn = get_db_connection()
        user = conn.execute('SELECT * FROM users WHERE username = ? AND password = ?', (usuario, clave)).fetchone()
        conn.close()
        if user:
            session['user'] = usuario
            return redirect('/dashboard')
        else:
            return "Credenciales incorrectas"
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect('/')
    conn = get_db_connection()
    items = conn.execute('SELECT * FROM items').fetchall()
    conn.close()
    return render_template('crud.html', items=items)

@app.route('/add', methods=['POST'])
def add():
    if 'user' not in session:
        return redirect('/')
    nombre = request.form['name']
    conn = get_db_connection()
    conn.execute('INSERT INTO items (name) VALUES (?)', (nombre,))
    conn.commit()
    conn.close()
    return redirect('/dashboard')

@app.route('/delete/<int:id>')
def delete(id):
    if 'user' not in session:
        return redirect('/')
    conn = get_db_connection()
    conn.execute('DELETE FROM items WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect('/dashboard')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
