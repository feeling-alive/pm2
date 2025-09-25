from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit, QPushButton,
    QMessageBox, QGroupBox
)
from PyQt6.QtCore import Qt
from db import (
    get_user_by_login, update_last_login,
    increment_failed_attempts, block_user, check_and_block_inactive
)
from forms.change_password_form import ChangePasswordForm
from forms.admin_panel_form import AdminPanelForm
from datetime import datetime, timedelta

class LoginForm(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout()
        group = QGroupBox("Авторизация")
        group_layout = QVBoxLayout()

        self.login_label = QLabel("Логин:")
        self.login_entry = QLineEdit()

        self.pass_label = QLabel("Пароль:")
        self.pass_entry = QLineEdit()
        self.pass_entry.setEchoMode(QLineEdit.EchoMode.Password)

        self.login_btn = QPushButton("Войти")
        self.login_btn.clicked.connect(self.login)

        group_layout.addWidget(self.login_label)
        group_layout.addWidget(self.login_entry)
        group_layout.addWidget(self.pass_label)
        group_layout.addWidget(self.pass_entry)
        group_layout.addWidget(self.login_btn)
        group.setLayout(group_layout)

        layout.addWidget(group)
        self.setLayout(layout)
        self.setMinimumSize(400, 300)
        self.login_entry.setFocus()

    def login(self):
        login = self.login_entry.text().strip()
        password = self.pass_entry.text().strip()

        if not login or not password:
            QMessageBox.critical(self, "Ошибка",
                                 "Поля 'Логин' и 'Пароль' обязательны!")
            return

        user = get_user_by_login(login)

        # Неверный логин или пароль
        if not user or user.password != password:
            if user:
                count = increment_failed_attempts(user.user_id)
                if count >= 3:
                    block_user(user.user_id)
                    QMessageBox.critical(self, "Ошибка",
                                         "Вы заблокированы. Обратитесь к администратору.")
                    return
            QMessageBox.critical(self, "Ошибка",
                                 "Вы ввели неверный логин или пароль. Проверьте данные.")
            return

        # Проверка блокировки и неактивности
        if user.blocked or check_and_block_inactive(user):
            QMessageBox.critical(self, "Ошибка",
                                 "Вы заблокированы. Обратитесь к администратору.")
            return

        # Успешная авторизация: обновляем last_login и сбрасываем failed_attempts
        update_last_login(user.user_id, datetime.now())

        # Первый вход — смена пароля
        if user.first_login:
            self.parent.setCentralWidget(
                ChangePasswordForm(user, self.parent)
            )
        else:
            QMessageBox.information(self, "Успех",
                                    "Вы успешно авторизовались")
            if user.role == "Administrator":
                from forms.admin_panel_form import AdminPanelForm
                self.parent.setCentralWidget(
                    AdminPanelForm(self.parent)
                )
            elif user.role == "User":
                from forms.user_dashboard_form import UserDashboardForm
                self.parent.setCentralWidget(
                    UserDashboardForm(user, self.parent)
                )