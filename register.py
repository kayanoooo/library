import sqlite3
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox

class RegisterWindow(QWidget):
    def __init__(self, login_window):  # Передаем окно авторизации в конструктор
        super().__init__()
        self.login_window = login_window  # Сохраняем окно авторизации
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Регистрация')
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

        self.register_button = QPushButton('Зарегистрироваться', self)
        self.register_button.clicked.connect(self.register)
        self.layout.addWidget(self.register_button)

        self.setLayout(self.layout)

    def register(self):
        username = self.username_input.text()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(self, 'Ошибка', 'Логин и пароль не могут быть пустыми')
            return

        # Проверяем, есть ли уже администратор в системе
        if self.is_admin_exists():
            role = "reader"  # Если администратор уже есть, регистрируем как обычного пользователя
        else:
            role = "admin"  # Если администратора нет, регистрируем как администратора

        if self.add_user(username, password, role):
            QMessageBox.information(self, 'Успех', 'Регистрация прошла успешно')
            self.close()  # Закрываем окно регистрации
            self.login_window.show()  # Показываем окно авторизации
        else:
            QMessageBox.warning(self, 'Ошибка', 'Пользователь с таким логином уже существует')

    def is_admin_exists(self):
        """Проверяет, существует ли уже администратор в системе."""
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT COUNT(*) FROM Users WHERE role = ?', ('admin',))
        count = cursor.fetchone()[0]
        conn.close()
        return count > 0

    def add_user(self, username, password, role):
        """Добавляет нового пользователя в базу данных."""
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        try:
            cursor.execute('BEGIN TRANSACTION')
            cursor.execute('SELECT * FROM Users WHERE username = ?', (username,))
            user = cursor.fetchone()
            if user:
                return False

            cursor.execute('''
            INSERT INTO Users (username, password, role, registration_date)
            VALUES (?, ?, ?, DATE('now'))
            ''', (username, password, role))
            conn.commit()
            return True
        except sqlite3.Error as e:
            print(f"Ошибка при добавлении пользователя: {e}")
            conn.rollback()
            return False
        finally:
            conn.close()