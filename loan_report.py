from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QDateEdit, QPushButton
import sqlite3

class LoanReportWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Отчет по выдаче книг')
        self.layout = QVBoxLayout()

        self.start_date_input = QDateEdit(self)
        self.start_date_input.setDisplayFormat('yyyy-MM-dd')
        self.layout.addWidget(self.start_date_input)

        self.end_date_input = QDateEdit(self)
        self.end_date_input.setDisplayFormat('yyyy-MM-dd')
        self.layout.addWidget(self.end_date_input)

        self.generate_button = QPushButton('Сгенерировать отчет', self)
        self.generate_button.clicked.connect(self.generate_report)
        self.layout.addWidget(self.generate_button)

        self.report_table = QTableWidget(self)
        self.report_table.setColumnCount(4)
        self.report_table.setHorizontalHeaderLabels(['Читатель', 'Книга', 'Дата выдачи', 'Дата возврата'])
        self.layout.addWidget(self.report_table)

        self.setLayout(self.layout)

    def generate_report(self):
        start_date = self.start_date_input.date().toString('yyyy-MM-dd')
        end_date = self.end_date_input.date().toString('yyyy-MM-dd')

        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('''
        SELECT Readers.full_name, Books.title, Loans.loan_date, Loans.return_date
        FROM Loans
        JOIN Readers ON Loans.reader_id = Readers.id
        JOIN Books ON Loans.book_id = Books.id
        WHERE Loans.loan_date BETWEEN ? AND ?
        ''', (start_date, end_date))
        report = cursor.fetchall()
        conn.close()

        self.report_table.setRowCount(len(report))
        for row, entry in enumerate(report):
            for col, item in enumerate(entry):
                self.report_table.setItem(row, col, QTableWidgetItem(str(item)))

if __name__ == "__main__":
    app = QApplication([])
    window = LoanReportWindow()
    window.show()
    app.exec_()