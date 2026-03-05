from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QMessageBox
import sqlite3
from PyQt5.QtCore import pyqtSignal

class DeleteBookWindow(QWidget):
    bookDeleted = pyqtSignal()

    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Удалить книгу')
        self.layout = QVBoxLayout()

        self.book_selector = QComboBox(self)
        self.load_book_titles()
        self.layout.addWidget(self.book_selector)

        self.delete_button = QPushButton('Удалить книгу', self)
        self.delete_button.clicked.connect(self.delete_book)
        self.layout.addWidget(self.delete_button)

        self.setLayout(self.layout)

    def load_book_titles(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, title FROM Books')
        books = cursor.fetchall()
        conn.close()

        for book in books:
            self.book_selector.addItem(book[1], userData=book[0])

    def delete_book(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            book_id = self.book_selector.currentData()

            reply = QMessageBox.question(self, 'Подтверждение', 'Вы уверены, что хотите удалить эту книгу?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                conn = sqlite3.connect('library.db')
                cursor = conn.cursor()
                cursor.execute('DELETE FROM Books WHERE id=?', (book_id,))
                conn.commit()
                conn.close()

                QMessageBox.information(self, 'Успех', 'Книга удалена')
                self.bookDeleted.emit()
                self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для удаления книги")