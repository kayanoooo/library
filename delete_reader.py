from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QComboBox, QPushButton, QMessageBox
import sqlite3

class DeleteReaderWindow(QWidget):
    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Удалить читателя')
        self.layout = QVBoxLayout()

        self.reader_selector = QComboBox(self)
        self.load_reader_names()
        self.layout.addWidget(self.reader_selector)

        self.delete_button = QPushButton('Удалить читателя', self)
        self.delete_button.clicked.connect(self.delete_reader)
        self.layout.addWidget(self.delete_button)

        self.setLayout(self.layout)

    def load_reader_names(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, full_name FROM Readers')
        readers = cursor.fetchall()
        conn.close()

        for reader in readers:
            self.reader_selector.addItem(reader[1], userData=reader[0])

    def delete_reader(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            reader_id = self.reader_selector.currentData()

            reply = QMessageBox.question(self, 'Подтверждение', 'Вы уверены, что хотите удалить этого читателя?', QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
            if reply == QMessageBox.Yes:
                conn = sqlite3.connect('library.db')
                cursor = conn.cursor()
                cursor.execute('DELETE FROM Readers WHERE id=?', (reader_id,))
                conn.commit()
                conn.close()

                QMessageBox.information(self, 'Успех', 'Читатель удален')
                self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для удаления читателя")