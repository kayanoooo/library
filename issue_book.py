from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QMessageBox, QDateEdit
import sqlite3
from PyQt5.QtCore import pyqtSignal, QDate

class IssueBookWindow(QWidget):
    bookIssued = pyqtSignal()

    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Выдать книгу')
        self.layout = QVBoxLayout()

        self.book_selector = QComboBox(self)
        self.load_book_titles()
        self.layout.addWidget(self.book_selector)

        self.reader_selector = QComboBox(self)
        self.load_reader_names()
        self.layout.addWidget(self.reader_selector)

        self.issue_date_input = QDateEdit(self)
        self.issue_date_input.setDate(QDate.currentDate())
        self.layout.addWidget(self.issue_date_input)

        self.issue_button = QPushButton('Выдать книгу', self)
        self.issue_button.clicked.connect(self.issue_book)
        self.layout.addWidget(self.issue_button)

        self.setLayout(self.layout)

    def load_book_titles(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, title FROM Books WHERE available = 1')
        books = cursor.fetchall()
        conn.close()

        for book in books:
            self.book_selector.addItem(book[1], userData=book[0])

    def load_reader_names(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, full_name FROM Readers')
        readers = cursor.fetchall()
        conn.close()

        for reader in readers:
            self.reader_selector.addItem(reader[1], userData=reader[0])

    def issue_book(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            book_id = self.book_selector.currentData()
            reader_id = self.reader_selector.currentData()
            issue_date = self.issue_date_input.date().toString('yyyy-MM-dd')

            conn = sqlite3.connect('library.db')
            cursor = conn.cursor()
            cursor.execute('''
            INSERT INTO Loans (book_id, reader_id, loan_date, return_date)
            VALUES (?, ?, ?, NULL)
            ''', (book_id, reader_id, issue_date))
            cursor.execute('UPDATE Books SET available = 0 WHERE id = ?', (book_id,))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Книга выдана')
            self.bookIssued.emit()
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для выдачи книги")