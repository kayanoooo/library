from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem
import sqlite3

class SearchBooksWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Поиск книг')
        self.layout = QVBoxLayout()

        self.title_input = QLineEdit(self)
        self.title_input.setPlaceholderText('Название')
        self.layout.addWidget(self.title_input)

        self.author_input = QLineEdit(self)
        self.author_input.setPlaceholderText('Автор')
        self.layout.addWidget(self.author_input)

        self.genre_input = QLineEdit(self)
        self.genre_input.setPlaceholderText('Жанр')
        self.layout.addWidget(self.genre_input)

        self.isbn_input = QLineEdit(self)
        self.isbn_input.setPlaceholderText('ISBN')
        self.layout.addWidget(self.isbn_input)

        self.search_button = QPushButton('Поиск', self)
        self.search_button.clicked.connect(self.search_books)
        self.layout.addWidget(self.search_button)

        self.table = QTableWidget(self)
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['ID', 'Название', 'Автор', 'Жанр', 'ISBN', 'Год издания'])
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)

    def search_books(self):
        title = self.title_input.text()
        author = self.author_input.text()
        genre = self.genre_input.text()
        isbn = self.isbn_input.text()

        query = 'SELECT * FROM Books WHERE 1=1'
        params = []

        if title:
            query += ' AND title LIKE ?'
            params.append(f'%{title}%')
        if author:
            query += ' AND author LIKE ?'
            params.append(f'%{author}%')
        if genre:
            query += ' AND genre LIKE ?'
            params.append(f'%{genre}%')
        if isbn:
            query += ' AND isbn LIKE ?'
            params.append(f'%{isbn}%')

        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute(query, params)
        books = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(books))
        for row, book in enumerate(books):
            for col, item in enumerate(book):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))