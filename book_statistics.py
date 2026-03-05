from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel
import sqlite3

class BookStatisticsWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Статистика по книгам')
        self.layout = QVBoxLayout()

        self.available_label = QLabel(self)
        self.layout.addWidget(self.available_label)

        self.loaned_label = QLabel(self)
        self.layout.addWidget(self.loaned_label)

        self.overdue_label = QLabel(self)
        self.layout.addWidget(self.overdue_label)

        self.load_statistics()

        self.setLayout(self.layout)

    def load_statistics(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # Количество доступных книг
        cursor.execute('SELECT COUNT(*) FROM Books WHERE available = 1')
        available_count = cursor.fetchone()[0]
        self.available_label.setText(f'Доступно книг: {available_count}')

        # Количество выданных книг
        cursor.execute('SELECT COUNT(*) FROM Loans WHERE return_date IS NULL')
        loaned_count = cursor.fetchone()[0]
        self.loaned_label.setText(f'Выдано книг: {loaned_count}')

        # Количество просроченных книг
        cursor.execute('''
        SELECT COUNT(*)
        FROM Loans
        WHERE return_date IS NULL AND loan_date < date('now', '-30 days')
        ''')
        overdue_count = cursor.fetchone()[0]
        self.overdue_label.setText(f'Просрочено книг: {overdue_count}')

        conn.close()

if __name__ == "__main__":
    app = QApplication([])
    window = BookStatisticsWindow()
    window.show()
    app.exec_()