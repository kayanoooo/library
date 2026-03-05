from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
import sqlite3

class ViewBooksWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Просмотр книг')
        self.layout = QVBoxLayout()

        self.table = QTableWidget(self)
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels(['ID', 'Название', 'Автор', 'Жанр', 'ISBN', 'Год издания'])
        self.layout.addWidget(self.table)

        self.load_books()

        self.setLayout(self.layout)

    def load_books(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Books')
        books = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(books))
        for row, book in enumerate(books):
            for col, item in enumerate(book):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))