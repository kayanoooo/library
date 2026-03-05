from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox, QComboBox
import sqlite3

class EditBookWindow(QWidget):
    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Редактировать книгу')
        self.layout = QVBoxLayout()

        self.book_selector = QComboBox(self)
        self.load_book_titles()
        self.layout.addWidget(self.book_selector)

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

        self.edit_button = QPushButton('Сохранить изменения', self)
        self.edit_button.clicked.connect(self.edit_book)
        self.layout.addWidget(self.edit_button)

        self.setLayout(self.layout)

    def load_book_titles(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, title FROM Books')
        books = cursor.fetchall()
        conn.close()

        for book in books:
            self.book_selector.addItem(book[1], userData=book[0])

    def edit_book(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            book_id = self.book_selector.currentData()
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
            UPDATE Books
            SET title=?, author=?, genre=?, isbn=?, year_published=?
            WHERE id=?
            ''', (title, author, genre, isbn, year, book_id))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Информация о книге обновлена')
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для редактирования книги")