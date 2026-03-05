from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QMessageBox, QDateEdit
import sqlite3
from PyQt5.QtCore import pyqtSignal, QDate

class ReturnBookWindow(QWidget):
    bookReturned = pyqtSignal()

    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Вернуть книгу')
        self.layout = QVBoxLayout()

        self.loan_selector = QComboBox(self)
        self.load_loans()
        self.layout.addWidget(self.loan_selector)

        self.return_date_input = QDateEdit(self)
        self.return_date_input.setDate(QDate.currentDate())
        self.layout.addWidget(self.return_date_input)

        self.return_button = QPushButton('Вернуть книгу', self)
        self.return_button.clicked.connect(self.return_book)
        self.layout.addWidget(self.return_button)

        self.setLayout(self.layout)

    def load_loans(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('''
        SELECT Loans.id, Books.title, Readers.full_name, Loans.loan_date
        FROM Loans
        JOIN Books ON Loans.book_id = Books.id
        JOIN Readers ON Loans.reader_id = Readers.id
        WHERE Loans.return_date IS NULL
        ''')
        loans = cursor.fetchall()
        conn.close()

        for loan in loans:
            self.loan_selector.addItem(f'{loan[1]} ({loan[2]}, {loan[3]})', userData=loan[0])

    def return_book(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            loan_id = self.loan_selector.currentData()
            return_date = self.return_date_input.date().toString('yyyy-MM-dd')

            conn = sqlite3.connect('library.db')
            cursor = conn.cursor()
            cursor.execute('''
            UPDATE Loans
            SET return_date = ?
            WHERE id = ?
            ''', (return_date, loan_id))
            cursor.execute('''
            UPDATE Books
            SET available = 1
            WHERE id = (SELECT book_id FROM Loans WHERE id = ?)
            ''', (loan_id,))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Книга возвращена')
            self.bookReturned.emit()
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для возврата книги")