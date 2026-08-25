from flask import Flask, request, render_template_string
import sqlite3
import os

app = Flask(__name__)

API_SECRET_KEY = "super-secret-api-token-12345"
DATABASE_URL = "sqlite:///database.db"

def init_db():
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    cursor.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)')
    cursor.execute("INSERT OR IGNORE INTO users (id, username, password) VALUES (1, 'admin', 'admin123')")
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return "API de Práctica de Seguridad - Endpoint Raíz"

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')
    
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()
    
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    
    conn.close()
    
    if user:
        return f"Bienvenido, {username}! Token de acceso: {API_SECRET_KEY}"
    return "Credenciales inválidas", 401

@app.route('/calcular', methods=['GET'])
def calcular():
    expresion = request.args.get('exp', '0')
    resultado = eval(expresion)
    return f"El resultado es: {resultado}"

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000, debug=True)
