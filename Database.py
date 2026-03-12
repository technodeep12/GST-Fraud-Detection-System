import sqlite3

def init_db():
    conn = sqlite3.connect('gst_data.db')
    c = conn.cursor()
    
    # Table Create kar rahe hain
    c.execute('''
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            invoice_no TEXT NOT NULL,
            gstin TEXT NOT NULL,
            amount REAL,
            tax_amount REAL,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Dummy Data daal rahe hain testing ke liye
    dummy_data = [
        ('INV-1001', '27ABCDE1234F1Z5', 50000, 9000),
        ('INV-1002', '29XYZAB5678G1Z9', 20000, 3600)
    ]
    
    try:
        c.executemany('INSERT INTO transactions (invoice_no, gstin, amount, tax_amount) VALUES (?, ?, ?, ?)', dummy_data)
        conn.commit()
    except:
        pass # Ignore agar data pehle se hai

    conn.close()
    print("✅ Database & Table Created Successfully!")

if __name__ == '__main__':
    init_db()