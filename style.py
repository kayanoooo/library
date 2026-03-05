style = """
/* Общий стиль для всех окон */
QWidget {
    background-color: #f9f9f9; /* Пастельный фон */
    font-family: 'Trebuchet MS', sans-serif; /* Шрифт Trebuchet MS */
    font-size: 14px;
    color: #333333; /* Темно-серый цвет текста */
}

/* Стиль для кнопок */
QPushButton {
    background-color: #a8d5e5; /* Пастельный голубой */
    color: #000000; /* Черный текст */
    border: none;
    padding: 10px 20px;
    border-radius: 5px;
    font-size: 14px;
}

QPushButton:hover {
    background-color: #8bc3d1; /* Светлее голубой при наведении */
}

QPushButton:pressed {
    background-color: #72aab8; /* Еще светлее при нажатии */
}

/* Стиль для полей ввода */
QLineEdit {
    background-color: #ffffff; /* Белый фон */
    border: 1px solid #cccccc; /* Светло-серый бордер */
    padding: 8px;
    border-radius: 5px;
    font-size: 14px;
}

QLineEdit:focus {
    border: 1px solid #a8d5e5; /* Голубой бордер при фокусе */
}

/* Стиль для меток */
QLabel {
    color: #555555; /* Темно-серый текст */
    font-size: 14px;
}

/* Стиль для таблиц */
QTableWidget {
    background-color: #ffffff; /* Белый фон */
    border: 1px solid #cccccc; /* Светло-серый бордер */
    border-radius: 5px;
    font-size: 14px;
}

QTableWidget::item {
    padding: 8px;
}

QHeaderView::section {
    background-color: #a8d5e5; /* Пастельный голубой */
    color: #ffffff; /* Белый текст */
    padding: 10px;
    border: 1px solid #a8d5e5;
}

/* Стиль для комбобоксов */
QComboBox {
    background-color: #ffffff; /* Белый фон */
    border: 1px solid #cccccc; /* Светло-серый бордер */
    padding: 8px;
    border-radius: 5px;
    font-size: 14px;
}

QComboBox:focus {
    border: 1px solid #a8d5e5; /* Голубой бордер при фокусе */
}

/* Стиль для датапикеров */
QDateEdit {
    background-color: #ffffff; /* Белый фон */
    border: 1px solid #cccccc; /* Светло-серый бордер */
    padding: 8px;
    border-radius: 5px;
    font-size: 14px;
}

QDateEdit:focus {
    border: 1px solid #a8d5e5; /* Голубой бордер при фокусе */
}

/* Стиль для сообщений */
QMessageBox {
    background-color: #f9f9f9; /* Пастельный фон */
}

QMessageBox QLabel {
    color: #333333; /* Темно-серый текст */
}

QMessageBox QPushButton {
    background-color: #a8d5e5; /* Пастельный голубой */
    color: #000000; /* Черный текст */
    border: none;
    padding: 10px 20px;
    border-radius: 5px;
    font-size: 14px;
}

QMessageBox QPushButton:hover {
    background-color: #8bc3d1; /* Светлее голубой при наведении */
}

QMessageBox QPushButton:pressed {
    background-color: #72aab8; /* Еще светлее при нажатии */
}

/* Стиль для меню */
QMenuBar {
    background-color: #f9f9f9; /* Пастельный фон */
}

QMenuBar::item {
    padding: 5px 10px;
    background-color: transparent;
    color: #333333; /* Темно-серый текст */
}

QMenuBar::item:selected {
    background-color: #a8d5e5; /* Пастельный голубой при наведении */
    color: #ffffff; /* Белый текст */
}

QMenu {
    background-color: #ffffff; /* Белый фон */
    border: 1px solid #cccccc; /* Светло-серый бордер */
}

QMenu::item {
    padding: 5px 20px;
    color: #333333; /* Темно-серый текст */
}

QMenu::item:selected {
    background-color: #a8d5e5; /* Пастельный голубой при наведении */
    color: #ffffff; /* Белый текст */
}
"""