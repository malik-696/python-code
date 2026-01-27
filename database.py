import sqlite3

def initialize_db():
    conn = sqlite3.connect("pharmacy.db")
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inventory (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            quantity INTEGER,
            price REAL
        )
    """)
    conn.commit()
    conn.close()

def add_medicine(name, category, quantity, price):
    conn = sqlite3.connect("pharmacy.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO inventory (name, category, quantity, price) VALUES (?, ?, ?, ?)", 
                   (name, category, quantity, price))
    conn.commit()
    conn.close()

def fetch_medicine():
    conn = sqlite3.connect("pharmacy.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM inventory")
    data = cursor.fetchall()
    conn.close()
    return data