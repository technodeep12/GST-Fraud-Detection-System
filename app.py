from flask import Flask, render_template, request, redirect, url_for, session, jsonify
import sqlite3
import os

app = Flask(__name__)
app.secret_key = "gst_fraud_shield_mca_secret_key_2026"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "gst_data.db")

# ==================== DATABASE SETUP ====================
def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    
    # Users table with proper error handling
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password TEXT NOT NULL)''')
    
    # Transactions table (agar pehle se hai to ignore)
    c.execute('''CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    invoice_no TEXT,
                    gstin TEXT,
                    amount REAL,
                    tax_amount REAL)''')
    
    conn.commit()
    conn.close()
    print("✅ Database Initialized Successfully!")

init_db()

# ==================== REGISTER ROUTE (Fixed) ====================
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        if not username or not password:
            return render_template('register.html', error="Username and Password are required!")

        try:
            conn = sqlite3.connect(DB_PATH)
            c = conn.cursor()
            
            c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
            conn.close()
            
            print(f"✅ New user registered: {username}")
            return redirect(url_for('login'))
        
        except sqlite3.IntegrityError:
            return render_template('register.html', error="❌ Username already exists! Please choose another.")
        
        except Exception as e:
            print("Register Error:", e)
            return render_template('register.html', error="Something went wrong. Try again.")

    return render_template('register.html')


# ==================== LOGIN ROUTE ====================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '').strip()

        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = c.fetchone()
        conn.close()

        if user:
            session['user'] = username
            return redirect(url_for('home'))
        else:
            return render_template('login.html', error="Invalid username or password!")

    return render_template('login.html')





@app.route('/')
def home():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('index.html')

@app.route('/settings')
def settings():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('settings.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)