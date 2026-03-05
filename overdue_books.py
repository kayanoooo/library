from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
import sqlite3
from datetime import datetime, timedelta

class OverdueBooksWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Просроченные книги')
        self.layout = QVBoxLayout()

        self.table = QTableWidget(self)
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['ID', 'Книга', 'Читатель', 'Дата выдачи', 'Просрочка (дней)'])
        self.layout.addWidget(self.table)

        self.load_overdue_books()

        self.setLayout(self.layout)

    def load_overdue_books(self):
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

        overdue_loans = []
        for loan in loans:
            loan_date = datetime.strptime(loan[3], '%Y-%m-%d')
            days_overdue = (datetime.now() - loan_date).days
            if days_overdue > 30:  # Пример: 30 дней - срок возврата
                overdue_loans.append((*loan, days_overdue))

        self.table.setRowCount(len(overdue_loans))
        for row, loan in enumerate(overdue_loans):
            for col, item in enumerate(loan):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))

if __name__ == "__main__":
    app = QApplication([])
    window = OverdueBooksWindow()
    window.show()
    app.exec_()