from flask import Flask, request
import sqlite3

app = Flask(__name__)

# HARDCODED SECRET (Gitleaks will detect this GitHub token format)
GITHUB_TOKEN = "ghp_123456789012345678901234567890123456"

@app.route('/')
def index():
    return "Welcome to the Vulnerable DevSecOps App!"

@app.route('/search')
def search():
    user_input = request.args.get('q')
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    # SQL INJECTION VULNERABILITY (Semgrep will detect this)
    query = f"SELECT * FROM users WHERE name = '{user_input}'"
    cursor.execute(query)
    
    return str(cursor.fetchall())

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
