import sys
import random
import time
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QVBoxLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

words = [
    "ask","sad","dad","lad","fall","skill","sell",
    "all","shall","glass","flash","class","task",
    "salt","last","fast","salsa","alaska"
]

class TypingApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Typing Trainer")
        self.setGeometry(500,200,600,300)

        self.start_time = None
        self.correct = 0
        self.total = 0

        layout = QVBoxLayout()

        self.word_label = QLabel(random.choice(words))
        self.word_label.setFont(QFont("Arial",32))
        self.word_label.setAlignment(Qt.AlignCenter)

        self.input_box = QLineEdit()
        self.input_box.setFont(QFont("Arial",20))
        self.input_box.returnPressed.connect(self.check_word)

        self.stats = QLabel("WPM: 0 | Accuracy: 0%")
        self.stats.setAlignment(Qt.AlignCenter)
        self.stats.setFont(QFont("Arial",16))

        layout.addWidget(self.word_label)
        layout.addWidget(self.input_box)
        layout.addWidget(self.stats)

        self.setLayout(layout)

    def check_word(self):

        if self.start_time is None:
            self.start_time = time.time()

        typed = self.input_box.text()
        target = self.word_label.text()

        self.total += 1

        if typed == target:
            self.correct += 1

        self.input_box.clear()
        self.word_label.setText(random.choice(words))

        self.update_stats()

    def update_stats(self):

        elapsed = time.time() - self.start_time
        wpm = (self.correct / elapsed) * 60 if elapsed > 0 else 0
        accuracy = (self.correct/self.total)*100 if self.total>0 else 0

        self.stats.setText(f"WPM: {int(wpm)} | Accuracy: {int(accuracy)}%")

app = QApplication(sys.argv)
window = TypingApp()
window.show()
sys.exit(app.exec_())
