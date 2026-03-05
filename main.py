import sys
from PyQt5.QtWidgets import QApplication
from login import LoginWindow
from style import style

if __name__ == "__main__":
    from database import create_database
    create_database()

    app = QApplication(sys.argv)
    app.setStyleSheet(style)
    login_window = LoginWindow()
    login_window.show()
    sys.exit(app.exec_())                                                                   