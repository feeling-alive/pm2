from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QTableWidget, QTableWidgetItem, QGroupBox, QHeaderView, QComboBox
)
from db import (
    get_all_users, create_user, update_user, toggle_block
)

class AdminPanelForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.init_ui()
        self.load_users()

    def init_ui(self):
        self.setWindowTitle("Администрирование пользователей")
        self.resize(1200, 700)
        self.setMinimumSize(1200, 700)

        layout = QVBoxLayout()

        # Таблица пользователей
        self.table = QTableWidget()
        self.table.setColumnCount(6)
        self.table.setHorizontalHeaderLabels([
            "ID", "Логин", "Роль", "Заблокирован", "Попытки", "Последний вход"
        ])
        self.table.horizontalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.verticalHeader().setSectionResizeMode(
            QHeaderView.ResizeMode.ResizeToContents
        )

        layout.addWidget(self.table)

        # Форма добавления/редактирования
        form_group = QGroupBox("Добавить / Изменить пользователя")
        form_layout = QHBoxLayout()

        self.login_edit = QLineEdit()
        self.login_edit.setPlaceholderText("Логин")
        self.role_combo = QComboBox()
        self.role_combo.addItems(["Administrator", "User"])
        self.pass_edit = QLineEdit()
        self.pass_edit.setPlaceholderText("Пароль")

        self.add_btn = QPushButton("Добавить")
        self.edit_btn = QPushButton("Изменить")
        self.block_btn = QPushButton("Блок/Разблок")

        self.add_btn.clicked.connect(self.on_add)
        self.edit_btn.clicked.connect(self.on_edit)
        self.block_btn.clicked.connect(self.on_block)

        for w in (
            self.login_edit, self.role_combo, self.pass_edit,
            self.add_btn, self.edit_btn, self.block_btn
        ):
            form_layout.addWidget(w)
        form_group.setLayout(form_layout)
        layout.addWidget(form_group)

        self.setLayout(layout)

    def load_users(self):
        users = get_all_users()
        self.table.setRowCount(len(users))
        for row_idx, u in enumerate(users):
            values = [
                u.user_id, u.login, u.role,
                u.blocked, u.failed_attempts,
                u.last_login.strftime("%Y-%m-%d %H:%M") if u.last_login else ""
            ]
            for col, val in enumerate(values):
                item = QTableWidgetItem(str(val))
                self.table.setItem(row_idx, col, item)

    def on_add(self):
        login = self.login_edit.text().strip()
        role = self.role_combo.text().strip()
        password = self.pass_edit.text().strip()
        if not login or not role or not password:
            QMessageBox.critical(self, "Ошибка", "Все поля обязательны.")
            return
        success = create_user(login, role, password)
        if not success:
            QMessageBox.warning(self, "Внимание", "Пользователь уже существует.")
        self.load_users()

    def on_edit(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Внимание", "Выберите пользователя.")
            return
        user_id = int(self.table.item(row, 0).text())
        login = self.login_edit.text().strip()
        role = self.role_combo.currentText()
        if not login or not role:
            QMessageBox.critical(self, "Ошибка", "Логин и роль обязательны.")
            return
        update_user(user_id, login, role)
        self.load_users()

    def on_block(self):
        row = self.table.currentRow()
        if row < 0:
            QMessageBox.warning(self, "Внимание", "Выберите пользователя.")
            return
        user_id = int(self.table.item(row, 0).text())
        blocked = self.table.item(row, 3).text() == "True"
        toggle_block(user_id, not blocked)
        self.load_users()
