import sqlite3
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox
from register import RegisterWindow

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Авторизация')
        self.layout = QVBoxLayout()

        self.username_label = QLabel('Логин:', self)
        self.layout.addWidget(self.username_label)

        self.username_input = QLineEdit(self)
        self.layout.addWidget(self.username_input)

        self.password_label = QLabel('Пароль:', self)
        self.layout.addWidget(self.password_label)

        self.password_input = QLineEdit(self)
        self.password_input.setEchoMode(QLineEdit.Password)
        self.layout.addWidget(self.password_input)

        self.login_button = QPushButton('Войти', self)
        self.login_button.clicked.connect(self.login)
        self.layout.addWidget(self.login_button)

        self.register_label = QLabel('Нет аккаунта? <a href="#">Зарегистрироваться</a>', self)
        self.register_label.setOpenExternalLinks(False)
        self.register_label.linkActivated.connect(self.open_register_window)
        self.layout.addWidget(self.register_label)

        self.setLayout(self.layout)

    def login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        user_data = self.check_credentials(username, password)
        if user_data:
            self.accept(user_data)
        else:
            QMessageBox.warning(self, 'Ошибка', 'Неверный логин или пароль')

    def check_credentials(self, username, password):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM Users WHERE username = ? AND password = ?', (username, password))
        user = cursor.fetchone()
        conn.close()
        return user

    def accept(self, user_data):
        self.close()
        from mainui import MainWindow
        self.main_window = MainWindow(user_data)  # Передаем данные пользователя
        self.main_window.show()

    def open_register_window(self):
        self.register_window = RegisterWindow(self)  # Передаем текущее окно авторизации
        self.register_window.show()