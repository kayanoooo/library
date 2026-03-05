from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox
import sqlite3
from PyQt5.QtCore import pyqtSignal

class AddBookWindow(QWidget):
    bookAdded = pyqtSignal()

    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Добавить книгу')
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

        self.year_input = QLineEdit(self)
        self.year_input.setPlaceholderText('Год издания')
        self.layout.addWidget(self.year_input)

        self.add_button = QPushButton('Добавить', self)
        self.add_button.clicked.connect(self.add_book)
        self.layout.addWidget(self.add_button)

        self.setLayout(self.layout)

    def add_book(self):  # Убираем user_role из аргументов, так как он уже есть в self.user_role
        if self.user_role in ["admin", "librarian"]:
            title = self.title_input.text()
            author = self.author_input.text()
            genre = self.genre_input.text()
            isbn = self.isbn_input.text()
            year = self.year_input.text()

            if not title or not author or not genre or not isbn or not year:
                QMessageBox.warning(self, 'Ошибка', 'Заполните все поля')
                return

            try:
                year = int(year)
            except ValueError:
                QMessageBox.warning(self, 'Ошибка', 'Год издания должен быть числом')
                return

            conn = sqlite3.connect('library.db')
            cursor = conn.cursor()
            cursor.execute('''
            INSERT INTO Books (title, author, genre, isbn, year_published, available)
            VALUES (?, ?, ?, ?, ?, 1)
            ''', (title, author, genre, isbn, year))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Книга добавлена')
            self.bookAdded.emit()
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для добавления книги")