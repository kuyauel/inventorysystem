from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def get_db():
    return sqlite3.connect("inventory.db")

# Create table
def init_db():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            size TEXT,
            stock INTEGER,
            released INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = get_db()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM items")
    items = cursor.fetchall()
    conn.close()
    return render_template("index.html", items=items)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        name = request.form['name']
        size = request.form['size']
        stock = int(request.form['stock'])

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO items (name, size, stock) VALUES (?, ?, ?)", (name, size, stock))
        conn.commit()
        conn.close()
        return redirect('/')

    return render_template("add.html")

@app.route('/release/<int:id>', methods=['GET', 'POST'])
def release(id):
    if request.method == 'POST':
        qty = int(request.form['qty'])

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("UPDATE items SET stock = stock - ?, released = released + ? WHERE id = ?", (qty, qty, id))
        conn.commit()
        conn.close()

        return redirect('/')

    return render_template("release.html", id=id)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)