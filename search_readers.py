from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem
import sqlite3

class SearchReadersWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Поиск читателей')
        self.layout = QVBoxLayout()

        self.full_name_input = QLineEdit(self)
        self.full_name_input.setPlaceholderText('ФИО')
        self.layout.addWidget(self.full_name_input)

        self.card_number_input = QLineEdit(self)
        self.card_number_input.setPlaceholderText('Номер читательского билета')
        self.layout.addWidget(self.card_number_input)

        self.phone_input = QLineEdit(self)
        self.phone_input.setPlaceholderText('Телефон')
        self.layout.addWidget(self.phone_input)

        self.email_input = QLineEdit(self)
        self.email_input.setPlaceholderText('Email')
        self.layout.addWidget(self.email_input)

        self.search_button = QPushButton('Поиск', self)
        self.search_button.clicked.connect(self.search_readers)
        self.layout.addWidget(self.search_button)

        self.table = QTableWidget(self)
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['ID', 'ФИО', 'Номер билета', 'Телефон', 'Email'])
        self.layout.addWidget(self.table)

        self.setLayout(self.layout)

    def search_readers(self):
        full_name = self.full_name_input.text()
        card_number = self.card_number_input.text()
        phone = self.phone_input.text()
        email = self.email_input.text()

        query = 'SELECT * FROM Readers WHERE 1=1'
        params = []

        if full_name:
            query += ' AND full_name LIKE ?'
            params.append(f'%{full_name}%')
        if card_number:
            query += ' AND reader_card_number LIKE ?'
            params.append(f'%{card_number}%')
        if phone:
            query += ' AND phone LIKE ?'
            params.append(f'%{phone}%')
        if email:
            query += ' AND email LIKE ?'
            params.append(f'%{email}%')

        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute(query, params)
        readers = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(readers))
        for row, reader in enumerate(readers):
            for col, item in enumerate(reader):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))

if __name__ == "__main__":
    app = QApplication([])
    window = SearchReadersWindow()
    window.show()
    app.exec_()