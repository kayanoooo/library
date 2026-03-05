import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, QMessageBox, QVBoxLayout, QWidget, QLabel, QPushButton, QHBoxLayout, QGridLayout, QMenu
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QCoreApplication, Qt
import qtawesome as qta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import sqlite3

# Импортируем все окна
from add_book import AddBookWindow
from view_books import ViewBooksWindow
from edit_book import EditBookWindow
from delete_book import DeleteBookWindow
from search_books import SearchBooksWindow
from add_reader import AddReaderWindow
from view_readers import ViewReadersWindow
from edit_reader import EditReaderWindow
from delete_reader import DeleteReaderWindow
from search_readers import SearchReadersWindow
from issue_book import IssueBookWindow
from return_book import ReturnBookWindow
from view_loans import ViewLoansWindow
from overdue_books import OverdueBooksWindow
from book_statistics import BookStatisticsWindow
from reader_statistics import ReaderStatisticsWindow
from loan_report import LoanReportWindow
from changerole import ChangeUserRoleWindow

class MainWindow(QMainWindow):
    def __init__(self, user_data):
        super().__init__()
        self.user_data = user_data  # Передаем данные пользователя
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Система управления библиотекой')
        self.setGeometry(100, 100, 800, 600)

        # Создаем меню
        menu_bar = self.menuBar()

        # Меню "Книги"
        books_menu = menu_bar.addMenu('Книги')
        books_menu.setIcon(qta.icon('fa5s.book'))

        self.add_book_action = QAction(qta.icon('fa5s.plus'), 'Добавить книгу', self)
        self.add_book_action.triggered.connect(self.open_add_book_window)
        books_menu.addAction(self.add_book_action)

        self.view_books_action = QAction(qta.icon('fa5s.eye'), 'Просмотреть книги', self)
        self.view_books_action.triggered.connect(self.open_view_books_window)
        books_menu.addAction(self.view_books_action)

        self.edit_book_action = QAction(qta.icon('fa5s.edit'), 'Редактировать книгу', self)
        self.edit_book_action.triggered.connect(self.open_edit_book_window)
        books_menu.addAction(self.edit_book_action)

        self.delete_book_action = QAction(qta.icon('fa5s.trash-alt'), 'Удалить книгу', self)
        self.delete_book_action.triggered.connect(self.open_delete_book_window)
        books_menu.addAction(self.delete_book_action)

        self.search_books_action = QAction(qta.icon('fa5s.search'), 'Поиск книг', self)
        self.search_books_action.triggered.connect(self.open_search_books_window)
        books_menu.addAction(self.search_books_action)

        # Меню "Читатели"
        readers_menu = menu_bar.addMenu('Читатели')
        readers_menu.setIcon(qta.icon('fa5s.users'))

        self.add_reader_action = QAction(qta.icon('fa5s.plus'), 'Добавить читателя', self)
        self.add_reader_action.triggered.connect(self.open_add_reader_window)
        readers_menu.addAction(self.add_reader_action)

        self.view_readers_action = QAction(qta.icon('fa5s.eye'), 'Просмотреть читателей', self)
        self.view_readers_action.triggered.connect(self.open_view_readers_window)
        readers_menu.addAction(self.view_readers_action)

        self.edit_reader_action = QAction(qta.icon('fa5s.edit'), 'Редактировать читателя', self)
        self.edit_reader_action.triggered.connect(self.open_edit_reader_window)
        readers_menu.addAction(self.edit_reader_action)

        self.delete_reader_action = QAction(qta.icon('fa5s.trash-alt'), 'Удалить читателя', self)
        self.delete_reader_action.triggered.connect(self.open_delete_reader_window)
        readers_menu.addAction(self.delete_reader_action)

        self.search_readers_action = QAction(qta.icon('fa5s.search'), 'Поиск читателей', self)
        self.search_readers_action.triggered.connect(self.open_search_readers_window)
        readers_menu.addAction(self.search_readers_action)

        # Меню "Выдача и возврат книг"
        loans_menu = menu_bar.addMenu('Выдача и возврат книг')
        loans_menu.setIcon(qta.icon('fa5s.exchange-alt'))

        self.issue_book_action = QAction(qta.icon('fa5s.arrow-right'), 'Выдать книгу', self)
        self.issue_book_action.triggered.connect(self.open_issue_book_window)
        loans_menu.addAction(self.issue_book_action)

        self.return_book_action = QAction(qta.icon('fa5s.arrow-left'), 'Вернуть книгу', self)
        self.return_book_action.triggered.connect(self.open_return_book_window)
        loans_menu.addAction(self.return_book_action)

        self.view_loans_action = QAction(qta.icon('fa5s.history'), 'Просмотреть историю выдачи', self)
        self.view_loans_action.triggered.connect(self.open_view_loans_window)
        loans_menu.addAction(self.view_loans_action)

        self.overdue_books_action = QAction(qta.icon('fa5s.exclamation-triangle'), 'Просроченные книги', self)
        self.overdue_books_action.triggered.connect(self.open_overdue_books_window)
        loans_menu.addAction(self.overdue_books_action)

        # Меню "Статистика и отчеты"
        reports_menu = menu_bar.addMenu('Статистика и отчеты')
        reports_menu.setIcon(qta.icon('fa5s.chart-bar'))

        self.book_statistics_action = QAction(qta.icon('fa5s.book'), 'Статистика по книгам', self)
        self.book_statistics_action.triggered.connect(self.open_book_statistics_window)
        reports_menu.addAction(self.book_statistics_action)

        self.reader_statistics_action = QAction(qta.icon('fa5s.users'), 'Статистика по читателям', self)
        self.reader_statistics_action.triggered.connect(self.open_reader_statistics_window)
        reports_menu.addAction(self.reader_statistics_action)

        self.loan_report_action = QAction(qta.icon('fa5s.file-alt'), 'Отчет по выдаче книг', self)
        self.loan_report_action.triggered.connect(self.open_loan_report_window)
        reports_menu.addAction(self.loan_report_action)
        
        # Настройка меню в зависимости от роли пользователя
        self.setup_menu_for_role(self.user_data[3])

        # Центральный виджет с визуализацией данных
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)

        # Кнопки для быстрого доступа
        buttons_layout = QGridLayout()
        buttons_layout.addWidget(self.create_button(qta.icon('fa5s.book'), 'Книги', self.open_view_books_window), 0, 0)
        buttons_layout.addWidget(self.create_button(qta.icon('fa5s.users'), 'Читатели', self.open_view_readers_window), 0, 1)
        buttons_layout.addWidget(self.create_button(qta.icon('fa5s.exchange-alt'), 'Выдача и возврат', self.open_view_loans_window), 1, 0)
        buttons_layout.addWidget(self.create_button(qta.icon('fa5s.chart-bar'), 'Статистика', self.open_book_statistics_window), 1, 1)
        layout.addLayout(buttons_layout)

        # Визуализация данных
        self.figure = plt.figure()
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)

        self.load_statistics()

        # Пользовательский значок и ник
        user_layout = QHBoxLayout()
        user_icon = QLabel()
        user_icon.setPixmap(qta.icon('fa5s.user-circle', color='black').pixmap(40, 40))
        user_layout.addWidget(user_icon)

        user_name_label = QLabel(self.user_data[1])  # Отображаем ник пользователя
        user_layout.addWidget(user_name_label)

        # Всплывающее меню для пользователя
        user_menu = QMenu(self)
        profile_action = user_menu.addAction("Профиль")
        profile_action.triggered.connect(self.open_profile)
        logout_action = user_menu.addAction("Выход")
        logout_action.triggered.connect(self.logout)

        user_icon.setContextMenuPolicy(Qt.CustomContextMenu)
        user_icon.customContextMenuRequested.connect(lambda pos: user_menu.exec_(user_icon.mapToGlobal(pos)))

        layout.addLayout(user_layout)

        if self.user_data[3] == "admin":
            users_menu = menu_bar.addMenu('Пользователи')
            users_menu.setIcon(qta.icon('fa5s.users-cog'))

            change_role_action = QAction(qta.icon('fa5s.user-edit'), 'Изменить роль пользователя', self)
            change_role_action.triggered.connect(self.open_change_user_role_window)
            users_menu.addAction(change_role_action)

    def create_button(self, icon, text, callback):
        button = QPushButton(icon, text)
        button.clicked.connect(callback)
        button.setStyleSheet("font-size: 16px; padding: 10px;")
        return button

    def load_statistics(self):
        conn = sqlite3.connect('library.db')
        cursor = conn.cursor()

        # Количество доступных книг
        cursor.execute('SELECT COUNT(*) FROM Books WHERE available = 1')
        available_count = cursor.fetchone()[0]

        # Количество выданных книг
        cursor.execute('SELECT COUNT(*) FROM Loans WHERE return_date IS NULL')
        loaned_count = cursor.fetchone()[0]

        # Количество просроченных книг
        cursor.execute('''
        SELECT COUNT(*)
        FROM Loans
        WHERE return_date IS NULL AND loan_date < date('now', '-30 days')
        ''')
        overdue_count = cursor.fetchone()[0]

        conn.close()

        # Визуализация данных
        self.figure.clear()
        ax = self.figure.add_subplot(111)
        labels = ['Доступно', 'Выдано', 'Просрочено']
        counts = [available_count, loaned_count, overdue_count]
        colors = ['#a8d5e5', '#8bc3d1', '#72aab8']
        ax.bar(labels, counts, color=colors)
        ax.set_ylabel('Количество книг')
        ax.set_title('Статистика по книгам')
        self.canvas.draw()

    def open_profile(self):
        QMessageBox.information(self, "Профиль", f"Ник: {self.user_data[1]}\nРоль: {self.user_data[3]}\nДата регистрации: {self.user_data[4]}")

    def logout(self):
        self.close()
        from login import LoginWindow
        self.login_window = LoginWindow()
        self.login_window.show()

    def setup_menu_for_role(self, role):
        """Настройка меню в зависимости от роли пользователя."""
        if role not in ["admin", "librarian"]:
            # Удаляем пункты меню, недоступные для роли
            self.menuBar().removeAction(self.delete_book_action)
            self.menuBar().removeAction(self.edit_book_action)
            self.menuBar().removeAction(self.add_book_action)
            self.menuBar().removeAction(self.delete_reader_action)
            self.menuBar().removeAction(self.edit_reader_action)
            self.menuBar().removeAction(self.add_reader_action)
            self.menuBar().removeAction(self.issue_book_action)
            self.menuBar().removeAction(self.return_book_action)
            self.menuBar().removeAction(self.overdue_books_action)
            self.menuBar().removeAction(self.loan_report_action)

    def open_add_book_window(self):
        self.add_book_window = AddBookWindow(self.user_data[3])
        self.add_book_window.bookAdded.connect(self.load_statistics)
        self.add_book_window.show()

    def open_delete_book_window(self):
        self.delete_book_window = DeleteBookWindow(self.user_data[3])
        self.delete_book_window.bookDeleted.connect(self.load_statistics)
        self.delete_book_window.show()

    def open_issue_book_window(self):
        self.issue_book_window = IssueBookWindow(self.user_data[3])
        self.issue_book_window.bookIssued.connect(self.load_statistics)
        self.issue_book_window.show()

    def open_return_book_window(self):
        self.return_book_window = ReturnBookWindow(self.user_data[3])
        self.return_book_window.bookReturned.connect(self.load_statistics)
        self.return_book_window.show()

    def open_view_books_window(self):
        self.view_books_window = ViewBooksWindow()
        self.view_books_window.show()

    def open_edit_book_window(self):
        self.edit_book_window = EditBookWindow(self.user_data[3])
        self.edit_book_window.show()

    def open_search_books_window(self):
        self.search_books_window = SearchBooksWindow()
        self.search_books_window.show()

    def open_add_reader_window(self):
        self.add_reader_window = AddReaderWindow(self.user_data[3])
        self.add_reader_window.show()

    def open_view_readers_window(self):
        self.view_readers_window = ViewReadersWindow()
        self.view_readers_window.show()

    def open_edit_reader_window(self):
        self.edit_reader_window = EditReaderWindow(self.user_data[3])
        self.edit_reader_window.show()

    def open_delete_reader_window(self):
        self.delete_reader_window = DeleteReaderWindow(self.user_data[3])
        self.delete_reader_window.show()

    def open_search_readers_window(self):
        self.search_readers_window = SearchReadersWindow()
        self.search_readers_window.show()

    def open_view_loans_window(self):
        self.view_loans_window = ViewLoansWindow()
        self.view_loans_window.show()

    def open_overdue_books_window(self):
        self.overdue_books_window = OverdueBooksWindow()
        self.overdue_books_window.show()

    def open_book_statistics_window(self):
        self.book_statistics_window = BookStatisticsWindow()
        self.book_statistics_window.show()

    def open_reader_statistics_window(self):
        self.reader_statistics_window = ReaderStatisticsWindow()
        self.reader_statistics_window.show()

    def open_loan_report_window(self):
        self.loan_report_window = LoanReportWindow()
        self.loan_report_window.show()

    def open_change_user_role_window(self):
        """Открывает окно для изменения роли пользователя."""
        self.change_user_role_window = ChangeUserRoleWindow()
        self.change_user_role_window.show()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec_())