from PyQt6.QtWidgets import QApplication, QMainWindow
from forms.login_form import LoginForm
from styles import QSS
import db
import sys

class UKManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(QSS)
        self.setWindowTitle("UK_Manager")
        self.setCentralWidget(LoginForm(self))
        user = db.get_user_by_login('admin')
        print(user.login if user else "No user")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UKManager()
    window.show()
    sys.exit(app.exec())