from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox, QPushButton, QTableWidget, QTableWidgetItem, QMessageBox
import sqlite3

class ChangeUserRoleWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Изменение роли пользователя')
        self.layout = QVBoxLayout()

        # Таблица пользователей
        self.user_table = QTableWidget(self)
        self.user_table.setColumnCount(3)
        self.user_table.setHorizontalHeaderLabels(['ID', 'Логин', 'Роль'])
        self.layout.addWidget(self.user_table)

        # Выбор роли
        role_layout = QHBoxLayout()
        self.role_label = QLabel('Новая роль:', self)
        role_layout.addWidget(self.role_label)

        self.role_selector = QComboBox(self)
        self.role_selector.addItems(['admin', 'librarian', 'reader'])
        role_layout.addWidget(self.role_selector)

        self.layout.addLayout(role_layout)

        # Кнопка "Сохранить"
        self.save_button = QPushButton('Сохранить', self)
        self.save_button.clicked.connect(self.save_role)
        self.layout.addWidget(self.save_button)

        self.setLayout(self.layout)

        # Загрузка пользователей
        self.load_users()

    def load_users(self):
        """Загрузка списка пользователей из базы данных."""
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        cursor.execute('SELECT id, username, role FROM Users')
        users = cursor.fetchall()
        conn.close()

        self.user_table.setRowCount(len(users))
        for row, user in enumerate(users):
            for col, item in enumerate(user):
                self.user_table.setItem(row, col, QTableWidgetItem(str(item)))

    def save_role(self):
        """Сохранение новой роли пользователя."""
        selected_row = self.user_table.currentRow()
        if selected_row == -1:
            QMessageBox.warning(self, 'Ошибка', 'Выберите пользователя')
            return

        user_id = self.user_table.item(selected_row, 0).text()
        new_role = self.role_selector.currentText()

        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()
        try:
            cursor.execute('UPDATE Users SET role = ? WHERE id = ?', (new_role, user_id))
            conn.commit()
            QMessageBox.information(self, 'Успех', 'Роль пользователя изменена')
            self.load_users()  # Обновляем таблицу
        except sqlite3.Error as e:
            QMessageBox.warning(self, 'Ошибка', f'Ошибка при изменении роли: {e}')
        finally:
            conn.close()