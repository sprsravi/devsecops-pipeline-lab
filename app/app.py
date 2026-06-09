from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/user')
def get_user():
    user_id = request.args.get('id')
    
    # Vulnerability 1: SQL Injection
    conn = sqlite3.connect('users.db')
    query = f"SELECT * FROM users WHERE id = {user_id}"
    result = conn.execute(query)
    return str(result.fetchall())

@app.route('/admin')
def admin():
    # Vulnerability 2: Hardcoded password
    password = "admin123"
    return f"Admin password is {password}"

@app.route('/file')
def read_file():
    # Vulnerability 3: Path traversal
    filename = request.args.get('name')
    with open(filename, 'r') as f:
        return f.read()

if __name__ == '__main__':
    app.run(debug=True)