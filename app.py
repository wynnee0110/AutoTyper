import sys
import time
import threading
import pyautogui
import keyboard
from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout
)
from PyQt6.QtWidgets import QTextEdit
from PyQt6.QtGui import QFont

running = False


def auto_type(text, delay, status_label):
    global running
    while running:
        pyautogui.typewrite(text)
        pyautogui.press("enter")
        time.sleep(delay)
    status_label.setText("Status: Stopped")


def start_typing(text_input, delay_input, status_label):
    global running
    if running:
        return

    text = text_input.text()
    delay = float(delay_input.text())

    running = True
    status_label.setText("Status: Typing...")

    threading.Thread(target=auto_type, args=(text, delay, status_label), daemon=True).start()


def stop_typing(status_label=None):
    global running
    running = False
    if status_label:
        status_label.setText("Status: Stopped")
    print("Stopped with F8")


# Global shortcut
keyboard.add_hotkey("f8", lambda: stop_typing())


class AutoTyperUI(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Auto-Typer")
        self.setFixedSize(500, 350)

        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        title = QLabel("Auto-Typer")
        title.setFont(QFont("Segoe UI", 16))
        layout.addWidget(title)

        # Text input
        layout.addWidget(QLabel("Text to type:"))
        
        self.text_input = QTextEdit()
        self.text_input.setFixedHeight(100) 
        layout.addWidget(self.text_input)

        # Delay input
        layout.addWidget(QLabel("Delay (seconds):"))
        self.delay_input = QLineEdit()
        self.delay_input.setText("1")
        layout.addWidget(self.delay_input)

        # Buttons row
        btn_row = QHBoxLayout()
        self.start_btn = QPushButton("Start")
        self.start_btn.clicked.connect(lambda: start_typing(self.text_input, self.delay_input, self.status_label))
        btn_row.addWidget(self.start_btn)

        self.stop_btn = QPushButton("Stop")
        self.stop_btn.clicked.connect(lambda: stop_typing(self.status_label))
        btn_row.addWidget(self.stop_btn)

        layout.addLayout(btn_row)

        # Status label
        self.status_label = QLabel("Status: Idle")
        layout.addWidget(self.status_label)

        # Hint
        hint = QLabel("Press F8 to STOP anytime.")
        hint.setFont(QFont("Segoe UI", 9))
        layout.addWidget(hint)

        self.setLayout(layout)


app = QApplication(sys.argv)
window = AutoTyperUI()
window.show()
sys.exit(app.exec())
