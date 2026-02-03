# This Python file uses the following encoding: utf-8
import sys
from PySide6.QtCore import QUrl
from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from PySide6.QtCore import QUrl, QTime
from PySide6.QtGui import QIcon


# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_MainWindow

class MainWindow(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_MainWindow()
        self.setWindowTitle("Music Player")
        self.ui.setupUi(self)

        self.ui.toolButtonPlay.setEnabled(False) #slider is at position 0 whenever we open the window

        self.player = QMediaPlayer()
        self.audio = QAudioOutput()

        self.player.setAudioOutput(self.audio)
        self.audio.setVolume(self.ui.horizontalSliderSound.value())

        self.ui.actionOpen_Music.triggered.connect(self.open_music)
        self.ui.toolButtonPlay.clicked.connect(self.play_music)
        self.ui.horizontalSliderSound.sliderMoved.connect(self.volume_slider_changed)
        self.ui.horizontalSliderPlay.sliderMoved.connect(self.play_slider_changed)
        self.ui.toolButtonPause.clicked.connect(self.pause_btn)
        self.ui.toolButtonStop.clicked.connect(self.stop_btn)
        self.ui.toolButtonSound.clicked.connect(self.volume_mute)

        # connect media player signals
        self.player.positionChanged.connect(self.position_changed)
        self.player.durationChanged.connect(self.duration_changed)


    def open_music(self):
        fileName, _ = QFileDialog.getOpenFileName(self, "Open Music")

        if fileName != '':
            self.player.setSource(QUrl.fromLocalFile(fileName))
            self.ui.toolButtonPlay.setEnabled(True)

    def play_music(self):
        if self.player.mediaStatus == QMediaPlayer.PlaybackState.PlayingState:
            self.player.pause()
        else:
            self.player.play()

    def position_changed(self, position):
        if(self.ui.horizontalSliderPlay.maximum() != self.player.duration()):
            self.ui.horizontalSliderPlay.setMaximum(self.player.duration())

        self.ui.horizontalSliderPlay.setValue(position)


        seconds = (position / 1000) % 60
        minutes = (position / 60000) % 60
        hours = (position / 2600000) % 24

        time = QTime(hours, minutes, seconds)
        self.ui.labelTimer.setText(time.toString())


    def duration_changed(self, duration):
        self.ui.horizontalSliderPlay.setRange(0, duration)


    def volume_slider_changed(self, position):
        self.audio.setVolume(position)

    def play_slider_changed(self, position):
        self.player.setPosition(position)

    def pause_btn(self):
        self.player.pause()
    def stop_btn(self):
        self.player.stop()

    def volume_mute(self):
        if(self.muted):
            self.audio.setMuted(True)
            self.ui.horizontalSliderSound.setValue(0)
            self.ui.toolButtonVolume.setIcon(QIcon("mute.png"))
            self.muted = False
        else:
            self.audio.setMuted(False)
            self.ui.horizontalSliderSound.setValue(50)
            self.ui.toolButtonSound.setIcon(QIcon("volume.png"))
            self.muted = True


if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MainWindow()
    widget.show()
    sys.exit(app.exec())
