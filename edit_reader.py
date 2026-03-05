from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox, QComboBox
import sqlite3

class EditReaderWindow(QWidget):
    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Редактировать читателя')
        self.layout = QVBoxLayout()

        self.reader_selector = QComboBox(self)
        self.load_reader_names()
        self.layout.addWidget(self.reader_selector)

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

        self.edit_button = QPushButton('Сохранить изменения', self)
        self.edit_button.clicked.connect(self.edit_reader)
        self.layout.addWidget(self.edit_button)

        self.setLayout(self.layout)

    def load_reader_names(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, full_name FROM Readers')
        readers = cursor.fetchall()
        conn.close()

        for reader in readers:
            self.reader_selector.addItem(reader[1], userData=reader[0])

    def edit_reader(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
            reader_id = self.reader_selector.currentData()
            full_name = self.full_name_input.text()
            card_number = self.card_number_input.text()
            phone = self.phone_input.text()
            email = self.email_input.text()

            if not full_name or not card_number or not phone or not email:
                QMessageBox.warning(self, 'Ошибка', 'Заполните все поля')
                return

            conn = sqlite3.connect('library.db')
            cursor = conn.cursor()
            cursor.execute('''
            UPDATE Readers
            SET full_name=?, reader_card_number=?, phone=?, email=?
            WHERE id=?
            ''', (full_name, card_number, phone, email, reader_id))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Информация о читателе обновлена')
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для редактирования читателя")