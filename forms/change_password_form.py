from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QMessageBox, QGroupBox
)
from db import verify_current_password, change_password
from forms.admin_panel_form import AdminPanelForm

class ChangePasswordForm(QWidget):
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.user = user
        self.parent = parent
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Смена пароля")
        self.setMinimumSize(400, 300)

        layout = QVBoxLayout()
        group = QGroupBox("Сменить пароль")
        group_layout = QVBoxLayout()

        self.current_label = QLabel("Текущий пароль:")
        self.current_entry = QLineEdit()
        self.current_entry.setEchoMode(QLineEdit.EchoMode.Password)

        self.new_label = QLabel("Новый пароль:")
        self.new_entry = QLineEdit()
        self.new_entry.setEchoMode(QLineEdit.EchoMode.Password)

        self.confirm_label = QLabel("Подтвердите пароль:")
        self.confirm_entry = QLineEdit()
        self.confirm_entry.setEchoMode(QLineEdit.EchoMode.Password)

        self.change_btn = QPushButton("Изменить пароль")
        self.change_btn.clicked.connect(self.on_change_clicked)

        for widget in (
            self.current_label, self.current_entry,
            self.new_label, self.new_entry,
            self.confirm_label, self.confirm_entry,
            self.change_btn
        ):
            group_layout.addWidget(widget)

        group.setLayout(group_layout)
        layout.addWidget(group)
        self.setLayout(layout)

    def on_change_clicked(self):
        current = self.current_entry.text().strip()
        new = self.new_entry.text().strip()
        confirm = self.confirm_entry.text().strip()

        if not current or not new or not confirm:
            QMessageBox.critical(self, "Ошибка", "Все поля обязательны для заполнения.")
            return

        if new != confirm:
            QMessageBox.critical(self, "Ошибка", "Новый пароль и подтверждение не совпадают.")
            return

        if not verify_current_password(self.user.user_id, current):
            QMessageBox.critical(self, "Ошибка", "Текущий пароль введён неверно.")
            return

        change_password(self.user.user_id, new)
        QMessageBox.information(self, "Успех", "Пароль успешно изменён.")

        if self.user.role == "Administrator":
            self.parent.setCentralWidget(AdminPanelForm(self.parent))
        else:
            QMessageBox.information(self, "Информация",
                                    "Перезапустите приложение для продолжения.")
