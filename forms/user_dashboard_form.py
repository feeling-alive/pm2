from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem,
    QPushButton, QGroupBox
)
from db import get_user_apartments, get_user_payments

class UserDashboardForm(QWidget):
    def __init__(self, user, parent=None):
        super().__init__(parent)
        self.user = user
        self.init_ui()
        self.load_data()

    def init_ui(self):
        self.setWindowTitle(f"Панель пользователя: {self.user.login}")
        self.resize(800, 600)
        self.setMinimumSize(800, 600)

        layout = QVBoxLayout()

        # Квартиры
        apt_group = QGroupBox("Мои квартиры")
        apt_layout = QVBoxLayout()
        self.apt_table = QTableWidget()
        self.apt_table.setColumnCount(3)
        self.apt_table.setHorizontalHeaderLabels([
            "ID", "ID здания", "Номер квартиры"
        ])
        apt_layout.addWidget(self.apt_table)
        apt_group.setLayout(apt_layout)
        layout.addWidget(apt_group)

        # Платежи
        pay_group = QGroupBox("История платежей")
        pay_layout = QVBoxLayout()
        self.pay_table = QTableWidget()
        self.pay_table.setColumnCount(5)
        self.pay_table.setHorizontalHeaderLabels(
            ["ID", "Квартира", "Период", "Начислено", "Оплачено"]
        )
        pay_layout.addWidget(self.pay_table)
        pay_group.setLayout(pay_layout)
        layout.addWidget(pay_group)

        self.refresh_btn = QPushButton("Обновить данные")
        self.refresh_btn.clicked.connect(self.load_data)
        layout.addWidget(self.refresh_btn)

        self.setLayout(layout)

    def load_data(self):
        # Загрузка квартир
        apts = get_user_apartments(self.user.login)
        self.apt_table.setRowCount(len(apts))
        for row, (apt_id, bld_id, apt_num) in enumerate(apts):
            for col, val in enumerate((apt_id, bld_id, apt_num)):
                self.apt_table.setItem(row, col, QTableWidgetItem(str(val)))

        pays = get_user_payments(self.user.login)
        self.pay_table.setRowCount(len(pays))
        for row, (pay_id, apt_id, period, charged, paid) in enumerate(pays):
            for col, val in enumerate((pay_id, apt_id, period, charged, paid)):
                self.pay_table.setItem(row, col, QTableWidgetItem(str(val)))