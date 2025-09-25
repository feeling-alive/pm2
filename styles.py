# styles.py
QSS = """
/* Базовая фон- и цветовая палитра */
QWidget {
    background-color: #f0f2f5;
    color: #333;
    font-family: "Segoe UI", Tahoma, sans-serif;
    font-size: 12pt;
}

/* Заголовки групп */
QGroupBox {
    font-weight: bold;
    font-size: 13pt;
    margin-top: 12px;
    border: 1px solid #ccc;
    border-radius: 8px;
    padding: 8px 12px 12px 12px;
    background-color: #fff;
}

QGroupBox::title {
    subcontrol-origin: margin;
    subcontrol-position: top left;
    padding: 0 6px;
}

/* Кнопки */
QPushButton {
    background-color: #409eff;
    color: white;
    border: none;
    border-radius: 6px;
    padding: 8px 16px;
    min-width: 80px;
    min-height: 30px;
}
QPushButton:hover {
    background-color: #66b1ff;
}
QPushButton:pressed {
    background-color: #307ecc;
}

/* Поля ввода */
QLineEdit {
    background-color: white;
    border: 1px solid #bbb;
    border-radius: 4px;
    padding: 6px 8px;
    min-height: 28px;
}
QLineEdit:focus {
    border: 1px solid #409eff;
}

/* Метки */
QLabel {
    padding: 2px;
}

/* Таблицы */
QTableWidget, QTableView {
    background-color: white;
    border: 1px solid #ccc;
    gridline-color: #eee;
    font-size: 11pt;
}
QHeaderView::section {
    background-color: #f5f7fa;
    padding: 4px;
    border: none;
    font-weight: bold;
}
QTableWidget::item {
    padding: 4px;
}

/* Сообщения */
QMessageBox QLabel {
    font-size: 11pt;
}
QMessageBox QPushButton {
    min-width: 60px;
    padding: 6px;
}

/* Основное окно */
QMainWindow {
    background-color: #f0f2f5;
}

/* Скроллбары */
QScrollBar:vertical {
    background: #f0f2f5;
    width: 10px;
    margin: 20px 0 20px 0;
}
QScrollBar::handle:vertical {
    background: #c1c1c1;
    min-height: 30px;
    border-radius: 5px;
}
QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0;
}

/* Окна диалогов */
QDialog {
    background-color: #f0f2f5;
}

QComboBox {
    background-color: white;
    border: 1px solid #bbb;
    border-radius: 4px;
    padding: 6px 8px;
    min-height: 28px;
    font-size: 12pt;
}
QComboBox:focus {
    border: 1px solid #409eff;
}
QComboBox::drop-down {
    subcontrol-origin: padding;
    subcontrol-position: top right;
    width: 20px;
    border-left: 1px solid #bbb;
    border-top-right-radius: 4px;
    border-bottom-right-radius: 4px;
    background-color: #f0f2f5;
}
QComboBox::down-arrow {
    image: url(/path/to/arrow-down-icon.png);
    width: 12px;
    height: 12px;
}
QComboBox QAbstractItemView {
    background-color: white;
    border: 1px solid #ccc;
    selection-background-color: #409eff;
    selection-color: white;
    outline: none;
}
"""
