# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QHBoxLayout, QLabel, QMainWindow,
    QMenu, QMenuBar, QSizePolicy, QSlider,
    QSpacerItem, QStatusBar, QToolButton, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"Music Player")
        MainWindow.resize(546, 268)
        self.actionOpen_Music = QAction(MainWindow)
        self.actionOpen_Music.setObjectName(u"actionOpen_Music")
        icon = QIcon(QIcon.fromTheme(QIcon.ThemeIcon.ListAdd))
        self.actionOpen_Music.setIcon(icon)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalSliderPlay = QSlider(self.centralwidget)
        self.horizontalSliderPlay.setObjectName(u"horizontalSliderPlay")
        self.horizontalSliderPlay.setStyleSheet(u"background-color: rgb(255, 255, 255);")
        self.horizontalSliderPlay.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout.addWidget(self.horizontalSliderPlay)

        self.labelTimer = QLabel(self.centralwidget)
        self.labelTimer.setObjectName(u"labelTimer")
        font = QFont()
        font.setPointSize(14)
        self.labelTimer.setFont(font)

        self.horizontalLayout.addWidget(self.labelTimer)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.toolButtonPlay = QToolButton(self.centralwidget)
        self.toolButtonPlay.setObjectName(u"toolButtonPlay")
        self.toolButtonPlay.setStyleSheet(u"background-color: rgb(246, 245, 244);\n"
"color: rgb(0, 0, 0);")
        icon1 = QIcon()
        icon1.addFile(u"play-button-arrowhead.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.toolButtonPlay.setIcon(icon1)

        self.horizontalLayout_2.addWidget(self.toolButtonPlay)

        self.toolButtonPause = QToolButton(self.centralwidget)
        self.toolButtonPause.setObjectName(u"toolButtonPause")
        self.toolButtonPause.setStyleSheet(u"background-color: rgb(246, 245, 244);\n"
"color: rgb(0, 0, 0);")
        icon2 = QIcon()
        icon2.addFile(u"pause.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.toolButtonPause.setIcon(icon2)

        self.horizontalLayout_2.addWidget(self.toolButtonPause)

        self.toolButtonStop = QToolButton(self.centralwidget)
        self.toolButtonStop.setObjectName(u"toolButtonStop")
        self.toolButtonStop.setStyleSheet(u"background-color: rgb(246, 245, 244);\n"
"color: rgb(0, 0, 0);\n"
"")
        icon3 = QIcon()
        icon3.addFile(u"stop.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.toolButtonStop.setIcon(icon3)

        self.horizontalLayout_2.addWidget(self.toolButtonStop)

        self.horizontalSpacer = QSpacerItem(278, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer)

        self.toolButtonSound = QToolButton(self.centralwidget)
        self.toolButtonSound.setObjectName(u"toolButtonSound")
        self.toolButtonSound.setStyleSheet(u"background-color: rgb(246, 245, 244);\n"
"color: rgb(0, 0, 0);\n"
"")
        icon4 = QIcon()
        icon4.addFile(u"sound.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.toolButtonSound.setIcon(icon4)

        self.horizontalLayout_2.addWidget(self.toolButtonSound)

        self.horizontalSliderSound = QSlider(self.centralwidget)
        self.horizontalSliderSound.setObjectName(u"horizontalSliderSound")
        self.horizontalSliderSound.setStyleSheet(u"background-color: rgb(205, 171, 143);")
        self.horizontalSliderSound.setOrientation(Qt.Orientation.Horizontal)

        self.horizontalLayout_2.addWidget(self.horizontalSliderSound)


        self.verticalLayout.addLayout(self.horizontalLayout_2)


        self.verticalLayout_2.addLayout(self.verticalLayout)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 546, 23))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionOpen_Music)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionOpen_Music.setText(QCoreApplication.translate("MainWindow", u"Open Music", None))
        self.labelTimer.setText(QCoreApplication.translate("MainWindow", u"00:00:00", None))
        self.toolButtonPlay.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.toolButtonPause.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.toolButtonStop.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.toolButtonSound.setText(QCoreApplication.translate("MainWindow", u"...", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

