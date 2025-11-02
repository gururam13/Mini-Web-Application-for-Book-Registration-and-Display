from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)
DATABASE = 'books.db'

# ---------- Database Setup ----------
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db_connection()
    conn.execute('''CREATE TABLE IF NOT EXISTS Book (
                        book_id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT NOT NULL,
                        author TEXT NOT NULL,
                        price REAL NOT NULL
                    )''')
    conn.commit()
    conn.close()

# ---------- Routes ----------
@app.route('/')
def home():
    return render_template('index.html')

# GET endpoint - Retrieve all books
@app.route('/books', methods=['GET'])
def get_books():
    conn = get_db_connection()
    books = conn.execute('SELECT * FROM Book').fetchall()
    conn.close()
    return jsonify([dict(row) for row in books])

# POST endpoint - Add a new book
@app.route('/books', methods=['POST'])
def add_book():
    new_book = request.get_json()
    title = new_book.get('title')
    author = new_book.get('author')
    price = new_book.get('price')

    if not (title and author and price):
        return jsonify({'error': 'Missing field(s)'}), 400

    conn = get_db_connection()
    conn.execute('INSERT INTO Book (title, author, price) VALUES (?, ?, ?)',
                 (title, author, price))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Book added successfully!'}), 201

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
