from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QMessageBox
import sqlite3

class AddReaderWindow(QWidget):
    def __init__(self, user_role):  # Добавляем user_role в конструктор
        super().__init__()
        self.user_role = user_role  # Сохраняем роль пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Добавить читателя')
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

        self.add_button = QPushButton('Добавить', self)
        self.add_button.clicked.connect(self.add_reader)
        self.layout.addWidget(self.add_button)

        self.setLayout(self.layout)

    def add_reader(self):  # Убираем user_role из аргументов
        if self.user_role in ["admin", "librarian"]:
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
            INSERT INTO Readers (full_name, reader_card_number, phone, email)
            VALUES (?, ?, ?, ?)
            ''', (full_name, card_number, phone, email))
            conn.commit()
            conn.close()

            QMessageBox.information(self, 'Успех', 'Читатель добавлен')
            self.close()
        else:
            QMessageBox.warning(self, "Ошибка", "У вас нет прав для добавления читателя")