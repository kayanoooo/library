from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTableWidget, QTableWidgetItem
import sqlite3

class ViewReadersWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Просмотр читателей')
        self.layout = QVBoxLayout()

        self.table = QTableWidget(self)
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(['ID', 'ФИО', 'Номер билета', 'Телефон', 'Email'])
        self.layout.addWidget(self.table)

        self.load_readers()

        self.setLayout(self.layout)

    def load_readers(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Readers')
        readers = cursor.fetchall()
        conn.close()

        self.table.setRowCount(len(readers))
        for row, reader in enumerate(readers):
            for col, item in enumerate(reader):
                self.table.setItem(row, col, QTableWidgetItem(str(item)))

if __name__ == "__main__":
    app = QApplication([])
    window = ViewReadersWindow()
    window.show()
    app.exec_()