import time

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import *

from clockStuff import *


class Logic(QMainWindow, Ui_MainWindow):
# while the like basic concepts of the stopwatch were from a google AI code, all the actual code used was human written in order to test and make sure it actually works
# the timer was simply reconstructed from what i learned making the stopwatch and common sense/coding knowledge
    TIMER_MAXIMUM = 59
    TIMER_MINIMUM = 0

    def __init__(self):

        super().__init__()
        self.setupUi(self)
        self.swMins = 0
        self.swSecs = 0
        self.swOn = False
        self.startTime = 0
        self.tmrHours = 0
        self.tmrMinutes = 0
        self.tmrSecs = 0
        self.timeOn = False
        self.lcdNumber.setDigitCount(12)
        self.lcdNumber.display(f"{self.swMins:02d}:{self.swSecs:05.2f}")
        self.lcdNumber_2.setDigitCount(12)
        self.lcdNumber_2.display(f"{self.tmrHours:02d}:{self.tmrMinutes:02d}:{self.tmrSecs:02d}")
        self.START.clicked.connect(self.startSW)
        self.STOP.clicked.connect(self.stopSW)
        self.RESET.clicked.connect(self.resetSW)
        self.timerIncrement.clicked.connect(lambda: self.incremMinutes(1))
        self.timerTencrement.clicked.connect(lambda: self.incremMinutes(10))
        self.timer30crement.clicked.connect(lambda: self.incremMinutes(30))
        self.timerHourcrement.clicked.connect(lambda: self.incremMinutes(60))
        self.timerDecrement.clicked.connect(lambda: self.incremMinutes(-1))
        self.timer10Decrement.clicked.connect(lambda: self.incremMinutes(-10))
        self.timer30Decrement.clicked.connect(lambda: self.incremMinutes(-30))
        self.timerHourDecrement.clicked.connect(lambda: self.incremMinutes(-60))
        self.timerStart.clicked.connect(self.timerGo)
        self.timerStop.clicked.connect(self.stopTimer)
        self.timerClear.clicked.connect(self.resetTimer)
    def startSW(self):
        """Turns on the stop watch."""
        self.swOn = True
        self.startTime = time.time()
        self.updateSW()

    def updateSW(self):
        """Runs every millisecond the stopwatch is on, updating it."""
        if self.swOn:
            self.swSecs = time.time() - self.startTime
            self.swMins = int(self.swSecs / 60)
            self.lcdNumber.display(f"{self.swMins:02d}:{self.swSecs:05.2f}")
            QTimer.singleShot(0, self.updateSW)

    def stopSW(self):
        """Stops the stopwatch."""
        if self.swOn:
            self.swSecs += time.time() - self.startTime
            self.swOn = False

    def resetSW(self):
        """Resets the stopwatch. Somewhat unnecessary, but exists."""
        if self.swOn:
            self.swOn = False
        self.swSecs = 0.00000
        self.swMins = 0
        self.lcdNumber.display(f"00:00.00")

    def updateTimerDisplay(self):
        """Updates timer display. Made it so I didn't have to see THAT giant string everywhere."""
        self.lcdNumber_2.display(f"{self.tmrHours:02d}:{self.tmrMinutes:02d}:{self.tmrSecs:02d}")

    def incremMinutes(self, amount: int):
        """Used both to increment and decrement the timer while it is not actively running."""
        if not self.timeOn:
            if amount >= 0:
                for i in range(amount):
                    self.tmrMinutes += 1
                    if self.tmrMinutes == Logic.TIMER_MINIMUM and self.tmrHours == Logic.TIMER_MINIMUM:
                        self.tmrMinutes = 0
                        self.tmrHours = 60
                        self.updateTimerDisplay()
                        return
                    elif self.tmrMinutes > Logic.TIMER_MAXIMUM:
                        self.tmrHours += 1
                        self.tmrMinutes = 0
                self.updateTimerDisplay()
            elif amount < 0:
                for i in range(abs(amount)):
                    if self.tmrMinutes == Logic.TIMER_MINIMUM and self.tmrHours == Logic.TIMER_MINIMUM:
                        self.updateTimerDisplay()
                        return
                    self.tmrMinutes -= 1
                    if self.tmrMinutes < Logic.TIMER_MINIMUM:
                        self.tmrHours = self.tmrHours - 1
                        self.tmrMinutes = 59
                self.updateTimerDisplay()

    def timerGo(self):
        """Named it that because apparently timerStart is already a function in one of the 2 time libraries I'm using. It starts the timer."""
        self.timeOn = True
        QTimer.singleShot(1000, self.updateTimer)

    def updateTimer(self):
        """Main loop of timer. This right here is my pride and joy..."""
        if self.timeOn:
            self.tmrSecs = self.tmrSecs - 1
            if self.tmrSecs <= 0:
                self.tmrMinutes = self.tmrMinutes - 1
                if self.tmrMinutes < 0:
                    self.tmrHours = self.tmrHours - 1
                    if self.tmrHours < 0:
                        self.timeOn = False
                        self.tmrSecs = 0
                        self.tmrMinutes = 0
                        self.tmrHours = 0
                        self.updateTimerDisplay()
                        return
                    self.tmrMinutes = 59
                self.tmrSecs = 59
            self.updateTimerDisplay()
            QTimer.singleShot(1000, self.updateTimer)

    def stopTimer(self):
        """Freezes timer. Won't reset it, so keep that in mind."""
        self.timeOn = False
        self.updateTimerDisplay()

    def resetTimer(self):
        """Resets the timer."""
        self.timeOn = False
        self.tmrSecs = 0
        self.tmrMinutes = 0
        self.tmrHours = 0
        self.updateTimerDisplay()