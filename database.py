import sqlite3

def create_database():
    conn = sqlite3.connect('library.db')
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Books (
        id INTEGER PRIMARY KEY,
        title TEXT,
        author TEXT,
        genre TEXT,
        isbn TEXT,
        year_published INTEGER,
        available INTEGER
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Readers (
        id INTEGER PRIMARY KEY,
        full_name TEXT,
        reader_card_number TEXT,
        phone TEXT,
        email TEXT
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Loans (
        id INTEGER PRIMARY KEY,
        book_id INTEGER,
        reader_id INTEGER,
        loan_date TEXT,
        return_date TEXT,
        FOREIGN KEY (book_id) REFERENCES Books(id),
        FOREIGN KEY (reader_id) REFERENCES Readers(id)
    )
    ''')

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS Users (
        id INTEGER PRIMARY KEY,
        username TEXT,
        password TEXT,
        role TEXT DEFAULT 'reader', -- Роль пользователя (admin, librarian, reader)
        registration_date TEXT DEFAULT CURRENT_DATE -- Дата регистрации
    )
    ''')

    conn.commit()
    conn.close()

if __name__ == "__main__":
    create_database()