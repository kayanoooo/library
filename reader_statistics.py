from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem
import sqlite3

class ReaderStatisticsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Статистика по читателям')
        self.layout = QVBoxLayout()

        self.books_on_hands_label = QLabel(self)
        self.layout.addWidget(self.books_on_hands_label)

        self.history_table = QTableWidget(self)
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(['Читатель', 'Книга', 'Дата выдачи', 'Дата возврата'])
        self.layout.addWidget(self.history_table)

        self.load_statistics()

        self.setLayout(self.layout)

    def load_statistics(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # Количество книг на руках у читателей
        cursor.execute('''
        SELECT Readers.full_name, COUNT(*)
        FROM Loans
        JOIN Readers ON Loans.reader_id = Readers.id
        WHERE Loans.return_date IS NULL
        GROUP BY Readers.id
        ''')
        books_on_hands = cursor.fetchall()
        self.books_on_hands_label.setText(f'Книг на руках у читателей: {len(books_on_hands)}')

        # История выдачи книг
        cursor.execute('''
        SELECT Readers.full_name, Books.title, Loans.loan_date, Loans.return_date
        FROM Loans
        JOIN Readers ON Loans.reader_id = Readers.id
        JOIN Books ON Loans.book_id = Books.id
        ''')
        history = cursor.fetchall()
        self.history_table.setRowCount(len(history))
        for row, entry in enumerate(history):
            for col, item in enumerate(entry):
                self.history_table.setItem(row, col, QTableWidgetItem(str(item)))

        conn.close()

if __name__ == "__main__":
    app = QApplication([])
    window = ReaderStatisticsWindow()
    window.show()
    app.exec_()