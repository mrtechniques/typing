import sys
import random
import time
from collections import defaultdict
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
import matplotlib.pyplot as plt

letters = list("asdfjkl;")

word_patterns = [
    "as", "sa", "dad", "sad", "ask", "lass",
    "fall", "skill", "shall", "flash", "glass"
]

class Particle:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.vx=random.uniform(-2,2)
        self.vy=random.uniform(-3,-1)
        self.life=30

class TypingApp(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Typing Trainer")
        self.setGeometry(400,150,900,600)
        self.setStyleSheet("background:#1e1e1e;color:white;")

        self.start_time=None
        self.correct=0
        self.total=0
        self.history=[]
        self.weak=defaultdict(int)
        self.particles=[]

        self.stack=QStackedLayout()
        self.start_screen()
        self.training_screen()

        self.setLayout(self.stack)

        self.timer=QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(30)

    def start_screen(self):

        screen=QWidget()
        layout=QVBoxLayout()

        title=QLabel("Typing Trainer")
        title.setFont(QFont("Arial",40))
        title.setAlignment(Qt.AlignCenter)

        btn=QPushButton("Start Practice")
        btn.setFont(QFont("Arial",20))
        btn.clicked.connect(lambda:self.stack.setCurrentIndex(1))

        layout.addWidget(title)
        layout.addWidget(btn)

        screen.setLayout(layout)
        self.stack.addWidget(screen)

    def training_screen(self):

        screen=QWidget()
        layout=QVBoxLayout()

        self.word=QLabel(self.new_word())
        self.word.setFont(QFont("Consolas",40))
        self.word.setAlignment(Qt.AlignCenter)

        self.input=QLineEdit()
        self.input.setFont(QFont("Consolas",24))
        self.input.returnPressed.connect(self.check)

        self.stats=QLabel("WPM:0 Accuracy:0%")
        self.stats.setAlignment(Qt.AlignCenter)

        self.keyboard=self.create_keyboard()

        graph_btn=QPushButton("Show Progress Graph")
        graph_btn.clicked.connect(self.graph)

        layout.addWidget(self.word)
        layout.addWidget(self.input)
        layout.addWidget(self.stats)
        layout.addWidget(self.keyboard)
        layout.addWidget(graph_btn)

        screen.setLayout(layout)
        self.stack.addWidget(screen)

    def create_keyboard(self):

        widget=QWidget()
        layout=QGridLayout()

        self.key_labels={}

        keys=list("qwertyuiopasdfghjklzxcvbnm")

        r=0;c=0
        for k in keys:

            lab=QLabel(k)
            lab.setAlignment(Qt.AlignCenter)
            lab.setFixedSize(40,40)
            lab.setStyleSheet("border:1px solid gray")

            layout.addWidget(lab,r,c)
            self.key_labels[k]=lab

            c+=1
            if c==10:
                r+=1
                c=0

        widget.setLayout(layout)
        return widget

    def new_word(self):

        weak_letter=max(self.weak,key=self.weak.get) if self.weak else None

        if weak_letter and random.random()<0.7:
            return weak_letter + random.choice(letters)

        return random.choice(word_patterns)

    def check(self):

        if self.start_time is None:
            self.start_time=time.time()

        typed=self.input.text()
        target=self.word.text()

        self.total+=1

        if typed==target:
            self.correct+=1
            self.spawn_particles()
        else:
            for c in typed:
                self.weak[c]+=1

        self.input.clear()
        self.word.setText(self.new_word())

        self.update_stats()

    def update_stats(self):

        elapsed=time.time()-self.start_time
        wpm=(self.correct/elapsed)*60 if elapsed>0 else 0
        acc=(self.correct/self.total)*100 if self.total else 0

        self.stats.setText(f"WPM:{int(wpm)} Accuracy:{int(acc)}%")

        self.history.append(wpm)

        self.highlight_keys()

    def highlight_keys(self):

        for k,l in self.key_labels.items():
            if k in self.weak and self.weak[k]>2:
                l.setStyleSheet("background:red")
            else:
                l.setStyleSheet("border:1px solid gray")

    def spawn_particles(self):

        for _ in range(10):
            self.particles.append(Particle(450,250))

    def animate(self):

        for p in self.particles:
            p.x+=p.vx
            p.y+=p.vy
            p.life-=1

        self.particles=[p for p in self.particles if p.life>0]

        self.update()

    def paintEvent(self,e):

        painter=QPainter(self)
        painter.setBrush(QColor(0,255,200))

        for p in self.particles:
            painter.drawEllipse(int(p.x),int(p.y),4,4)

    def graph(self):

        plt.plot(self.history)
        plt.title("Typing Speed Progress")
        plt.xlabel("Attempts")
        plt.ylabel("WPM")
        plt.show()

app=QApplication(sys.argv)
window=TypingApp()
window.show()
sys.exit(app.exec_())
