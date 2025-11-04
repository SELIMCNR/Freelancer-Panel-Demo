# login_view.py
from PyQt6.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QComboBox, QVBoxLayout
from utils.theme_manager import apply_theme
from utils.language_loader import load_language

class LoginView(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Freelancer Panel - Giriş")
        self.setFixedSize(400, 300)
        apply_theme(self)
        self.init_ui()

    def init_ui(self):
        self.username = QLineEdit()
        self.password = QLineEdit()
        self.password.setEchoMode(QLineEdit.EchoMode.Password)

        self.language_select = QComboBox()
        self.language_select.addItems(["Türkçe", "English"])
        
        self.theme_select = QComboBox()
        self.theme_select.addItems(["Light", "Dark", "Fluent"])

        self.login_button = QPushButton("Giriş Yap")

        layout = QVBoxLayout()
        layout.addWidget(QLabel("Kullanıcı Adı"))
        layout.addWidget(self.username)
        layout.addWidget(QLabel("Şifre"))
        layout.addWidget(self.password)
        layout.addWidget(QLabel("Dil"))
        layout.addWidget(self.language_select)
        layout.addWidget(QLabel("Tema"))
        layout.addWidget(self.theme_select)
        layout.addWidget(self.login_button)

        self.setLayout(layout)