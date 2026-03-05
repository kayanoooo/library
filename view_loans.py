from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
import sqlite3

class ViewLoansWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('История выдачи книг')
        self.layout = QVBoxLayout()

        self.table = QTableWidget(self)
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['ID', 'Книга', 'Читатель', 'Дата выдачи', 'Дата возврата'])
        self.layout.addWidget(self.table)

        self.load_loans()

        self.setLayout(self.layout)

    def load_loans(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('''
        SELECT Loans.id, Books.title, Readers.full_name, Loans.loan_date, Loans.return_date
        FROM Loans
        JOIN Books ON Loans.book_id = Books.id
        JOIN Readers ON Loans.reader_id = Readers.id
        ''')
        loans = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(loans))
        for row, loan in enumerate(loans):
            for col, item in enumerate(loan):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))

if __name__ == "__main__":
    app = QApplication([])
    window = ViewLoansWindow()
    window.show()
    app.exec_()