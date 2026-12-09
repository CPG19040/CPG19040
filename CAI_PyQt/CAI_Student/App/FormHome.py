# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'FormHome.ui'
##
## Created by: Qt User Interface Compiler version 6.11.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFrame, QGridLayout, QHBoxLayout,
    QLabel, QMainWindow, QPushButton, QScrollArea,
    QSizePolicy, QSpacerItem, QStackedWidget, QTabWidget,
    QVBoxLayout, QWidget)
import resources_rc

class Ui_FormHome(object):
    def setupUi(self, FormHome):
        if not FormHome.objectName():
            FormHome.setObjectName(u"FormHome")
        FormHome.resize(1360, 815)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.MinimumExpanding, QSizePolicy.Policy.MinimumExpanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(FormHome.sizePolicy().hasHeightForWidth())
        FormHome.setSizePolicy(sizePolicy)
        FormHome.setMinimumSize(QSize(1360, 815))
        icon = QIcon()
        icon.addFile(u":/Images/Images/bagCirlce.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        FormHome.setWindowIcon(icon)
        FormHome.setStyleSheet(u"* {\n"
"	font: 12pt \"Inter\";\n"
"}\n"
"\n"
"#btn_review, #btn_retake {\n"
"	border-image: url(:/Images/Images/btnWood.png);\n"
"	color: #FFF;\n"
"	font: 14pt \"BorderWall-OG55o\";\n"
"}\n"
"\n"
"#btn_review:hover, #btn_retake:hover {\n"
"	border-image: url(:/Images/Images/btnWoodGlow.png);\n"
"}")
        self.centralwidget = QWidget(FormHome)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"#centralwidget { border-image: url(:/Images/Images/Wall.svg) 0 0 0 0 stretch stretch; }\n"
"")
        self.verticalLayout_6 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.widget_WindowsButtons = QWidget(self.centralwidget)
        self.widget_WindowsButtons.setObjectName(u"widget_WindowsButtons")
        self.horizontalLayout_2 = QHBoxLayout(self.widget_WindowsButtons)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.label_gradingperiod = QLabel(self.widget_WindowsButtons)
        self.label_gradingperiod.setObjectName(u"label_gradingperiod")
        self.label_gradingperiod.setMinimumSize(QSize(170, 35))
        self.label_gradingperiod.setMaximumSize(QSize(16777215, 35))
        self.label_gradingperiod.setStyleSheet(u"#label_gradingperiod {\n"
"	background-color: #361f1c;\n"
"	color: rgb(249, 240, 107);\n"
"	font: 12pt \"Inter SemiBold\";\n"
"	border-radius: 15px;\n"
"}")
        self.label_gradingperiod.setAlignment(Qt.AlignCenter)
        self.label_gradingperiod.setWordWrap(True)
        self.label_gradingperiod.setMargin(0)
        self.label_gradingperiod.setIndent(10)

        self.horizontalLayout_2.addWidget(self.label_gradingperiod)

        self.horizontalSpacer_14 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_14)

        self.label_gradingperiod_2 = QLabel(self.widget_WindowsButtons)
        self.label_gradingperiod_2.setObjectName(u"label_gradingperiod_2")
        self.label_gradingperiod_2.setMinimumSize(QSize(800, 35))
        self.label_gradingperiod_2.setMaximumSize(QSize(16777215, 35))
        self.label_gradingperiod_2.setStyleSheet(u"QLabel {\n"
"	background-color: #361f1c;\n"
"	color: #d8bb96; /*rgb(249, 240, 107);*/\n"
"	font: 12pt \"Inter SemiBold\";\n"
"	border-radius: 15px;\n"
"	padding: 0px 10px;\n"
"}")
        self.label_gradingperiod_2.setAlignment(Qt.AlignCenter)
        self.label_gradingperiod_2.setWordWrap(True)
        self.label_gradingperiod_2.setMargin(0)
        self.label_gradingperiod_2.setIndent(10)

        self.horizontalLayout_2.addWidget(self.label_gradingperiod_2)

        self.horizontalSpacer_13 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer_13)

        self.btnMinimize = QPushButton(self.widget_WindowsButtons)
        self.btnMinimize.setObjectName(u"btnMinimize")
        self.btnMinimize.setMinimumSize(QSize(40, 40))
        self.btnMinimize.setMaximumSize(QSize(40, 40))
        self.btnMinimize.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMinimize.setStyleSheet(u"#btnMinimize { border-image: url(:/Images/Images/wood_round_min.png); }\n"
"#btnMinimize:hover { border-image: url(:/Images/Images/wood_round_min2.png); }")

        self.horizontalLayout_2.addWidget(self.btnMinimize)

        self.btnMaximize = QPushButton(self.widget_WindowsButtons)
        self.btnMaximize.setObjectName(u"btnMaximize")
        self.btnMaximize.setMinimumSize(QSize(40, 40))
        self.btnMaximize.setMaximumSize(QSize(40, 40))
        self.btnMaximize.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMaximize.setStyleSheet(u"#btnMaximize { border-image: url(:/Images/Images/wood_round_max.png); }\n"
"#btnMaximize:hover { border-image: url(:/Images/Images/wood_round_max2.png); }")

        self.horizontalLayout_2.addWidget(self.btnMaximize)

        self.btnClose = QPushButton(self.widget_WindowsButtons)
        self.btnClose.setObjectName(u"btnClose")
        self.btnClose.setMinimumSize(QSize(40, 40))
        self.btnClose.setMaximumSize(QSize(40, 40))
        self.btnClose.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnClose.setStyleSheet(u"#btnClose { border-image: url(:/Images/Images/wood_round_ex.png); }\n"
"#btnClose:hover { border-image: url(:/Images/Images/wood_round_ex2.png); }")

        self.horizontalLayout_2.addWidget(self.btnClose)


        self.verticalLayout_6.addWidget(self.widget_WindowsButtons)

        self.widget_2 = QWidget(self.centralwidget)
        self.widget_2.setObjectName(u"widget_2")
        self.horizontalLayout_3 = QHBoxLayout(self.widget_2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_left_panel = QWidget(self.widget_2)
        self.widget_left_panel.setObjectName(u"widget_left_panel")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.widget_left_panel.sizePolicy().hasHeightForWidth())
        self.widget_left_panel.setSizePolicy(sizePolicy1)
        self.widget_left_panel.setMinimumSize(QSize(280, 0))
        self.widget_left_panel.setMaximumSize(QSize(280, 16777215))
        self.widget_left_panel.setAutoFillBackground(False)
        self.widget_left_panel.setStyleSheet(u"widget_left_panel { background-color: rgb(205, 171, 143); border-radius: 20px; background-image: url(:/Images/Images/wood_nav_bar.jpeg) 0 0 0 0 stretch stretch; }")
        self.verticalLayout = QVBoxLayout(self.widget_left_panel)
        self.verticalLayout.setSpacing(17)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 50, 0, 0)
        self.widget_7 = QWidget(self.widget_left_panel)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setMinimumSize(QSize(210, 210))
        self.widget_7.setStyleSheet(u"background-color: transparent;")
        self.verticalLayout_15 = QVBoxLayout(self.widget_7)
        self.verticalLayout_15.setSpacing(0)
        self.verticalLayout_15.setObjectName(u"verticalLayout_15")
        self.verticalLayout_15.setContentsMargins(0, 0, 0, 0)
        self.widget_student_info = QWidget(self.widget_7)
        self.widget_student_info.setObjectName(u"widget_student_info")
        self.widget_student_info.setStyleSheet(u"#widget_student_info {\n"
"	background-color: transparent;\n"
"	border-bottom-right-radius: 15px;\n"
"	border-bottom-left-radius: 15px;\n"
"	border-image: url(:/Images/Images/slab2.png);\n"
"}")
        self.verticalLayout_13 = QVBoxLayout(self.widget_student_info)
        self.verticalLayout_13.setSpacing(0)
        self.verticalLayout_13.setObjectName(u"verticalLayout_13")
        self.verticalLayout_13.setContentsMargins(9, 20, -1, 29)
        self.widget_4 = QWidget(self.widget_student_info)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setMinimumSize(QSize(260, 250))
        self.widget_4.setMaximumSize(QSize(260, 250))
        self.widget_4.setStyleSheet(u"")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_4)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 5)
        self.horizontalSpacer_2 = QSpacerItem(58, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_2)

        self.widget_3 = QWidget(self.widget_4)
        self.widget_3.setObjectName(u"widget_3")
        self.widget_3.setMinimumSize(QSize(211, 215))
        self.widget_3.setMaximumSize(QSize(215, 215))
        self.widget_3.setStyleSheet(u"background-color: #c5562c;\n"
"border-radius: 105px;")
        self.verticalLayout_14 = QVBoxLayout(self.widget_3)
        self.verticalLayout_14.setSpacing(0)
        self.verticalLayout_14.setObjectName(u"verticalLayout_14")
        self.verticalLayout_14.setContentsMargins(5, 0, 0, 0)
        self.label_profilePic = QLabel(self.widget_3)
        self.label_profilePic.setObjectName(u"label_profilePic")
        self.label_profilePic.setMinimumSize(QSize(200, 200))
        self.label_profilePic.setMaximumSize(QSize(200, 200))
        self.label_profilePic.setStyleSheet(u"background-color: transparent;")
        self.label_profilePic.setPixmap(QPixmap(u":/Images/Images/student-user.png"))
        self.label_profilePic.setScaledContents(True)
        self.label_profilePic.setAlignment(Qt.AlignCenter)

        self.verticalLayout_14.addWidget(self.label_profilePic)


        self.horizontalLayout_4.addWidget(self.widget_3)

        self.horizontalSpacer_3 = QSpacerItem(58, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_4.addItem(self.horizontalSpacer_3)


        self.verticalLayout_13.addWidget(self.widget_4)

        self.label_firstname = QLabel(self.widget_student_info)
        self.label_firstname.setObjectName(u"label_firstname")
        self.label_firstname.setMinimumSize(QSize(0, 30))
        self.label_firstname.setStyleSheet(u"#label_firstname { background-color: transparent; color: rgb(255, 255, 255); font: 20pt \"Kissy Hugs\"; }")
        self.label_firstname.setAlignment(Qt.AlignCenter)
        self.label_firstname.setWordWrap(True)
        self.label_firstname.setMargin(0)
        self.label_firstname.setIndent(10)

        self.verticalLayout_13.addWidget(self.label_firstname)

        self.label_lastname = QLabel(self.widget_student_info)
        self.label_lastname.setObjectName(u"label_lastname")
        self.label_lastname.setMinimumSize(QSize(0, 30))
        font = QFont()
        font.setFamilies([u"Kissy Hugs"])
        font.setPointSize(15)
        font.setBold(False)
        font.setItalic(False)
        self.label_lastname.setFont(font)
        self.label_lastname.setStyleSheet(u"#label_lastname { background-color: transparent; font: 15pt \"Kissy Hugs\"; color: rgb(255, 255, 255); }")
        self.label_lastname.setAlignment(Qt.AlignCenter)
        self.label_lastname.setWordWrap(True)
        self.label_lastname.setMargin(0)
        self.label_lastname.setIndent(10)

        self.verticalLayout_13.addWidget(self.label_lastname)

        self.label_studentId = QLabel(self.widget_student_info)
        self.label_studentId.setObjectName(u"label_studentId")
        self.label_studentId.setMinimumSize(QSize(0, 30))
        font1 = QFont()
        font1.setFamilies([u"Inter SemiBold"])
        font1.setPointSize(12)
        font1.setBold(False)
        font1.setItalic(False)
        self.label_studentId.setFont(font1)
        self.label_studentId.setStyleSheet(u"background-color: transparent; color: #d8bb96; \n"
"font: 12pt \"Inter SemiBold\";")
        self.label_studentId.setAlignment(Qt.AlignCenter)
        self.label_studentId.setIndent(10)

        self.verticalLayout_13.addWidget(self.label_studentId)

        self.label_sectionName = QLabel(self.widget_student_info)
        self.label_sectionName.setObjectName(u"label_sectionName")
        self.label_sectionName.setMinimumSize(QSize(0, 30))
        self.label_sectionName.setFont(font1)
        self.label_sectionName.setStyleSheet(u"background-color: transparent; color: #d8bb96; font: 12pt \"Inter SemiBold\";")
        self.label_sectionName.setAlignment(Qt.AlignCenter)
        self.label_sectionName.setIndent(10)

        self.verticalLayout_13.addWidget(self.label_sectionName)


        self.verticalLayout_15.addWidget(self.widget_student_info)


        self.verticalLayout.addWidget(self.widget_7)

        self.verticalSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.widget_8 = QWidget(self.widget_left_panel)
        self.widget_8.setObjectName(u"widget_8")
        self.widget_8.setStyleSheet(u"")
        self.horizontalLayout_9 = QHBoxLayout(self.widget_8)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalSpacer_9 = QSpacerItem(53, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_9)

        self.btnSound = QPushButton(self.widget_8)
        self.btnSound.setObjectName(u"btnSound")
        self.btnSound.setMinimumSize(QSize(50, 50))
        self.btnSound.setMaximumSize(QSize(50, 50))
        self.btnSound.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnSound.setStyleSheet(u"#btnSound {\n"
"    border-image: url(:/Images/Images/speaker.png);\n"
"}\n"
"\n"
"#btnSound:hover {\n"
"    border-image: url(:/Images/Images/speaker_glow.png);\n"
"}\n"
"\n"
"#btnSound:checked {\n"
"    border-image: url(:/Images/Images/speaker_mute.png);\n"
"}\n"
"\n"
"#btnSound:checked:hover {\n"
"    border-image: url(:/Images/Images/speaker_mute_glow.png);\n"
"}")
        self.btnSound.setCheckable(True)

        self.horizontalLayout_9.addWidget(self.btnSound)

        self.horizontalSpacer_10 = QSpacerItem(53, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_9.addItem(self.horizontalSpacer_10)


        self.verticalLayout.addWidget(self.widget_8)

        self.widget_5 = QWidget(self.widget_left_panel)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setStyleSheet(u"")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_5)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalSpacer_4 = QSpacerItem(53, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_4)

        self.btnQuit = QPushButton(self.widget_5)
        self.btnQuit.setObjectName(u"btnQuit")
        self.btnQuit.setMinimumSize(QSize(110, 50))
        self.btnQuit.setMaximumSize(QSize(110, 50))
        self.btnQuit.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnQuit.setStyleSheet(u"#btnQuit { border-image: url(:/Images/Images/btnQuit.png); }\n"
"#btnQuit:hover { border-image: url(:/Images/Images/btnQuitGlow.png); }")

        self.horizontalLayout_5.addWidget(self.btnQuit)

        self.horizontalSpacer_5 = QSpacerItem(53, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_5.addItem(self.horizontalSpacer_5)


        self.verticalLayout.addWidget(self.widget_5)


        self.horizontalLayout_3.addWidget(self.widget_left_panel)

        self.widget_right_panel = QWidget(self.widget_2)
        self.widget_right_panel.setObjectName(u"widget_right_panel")
        self.widget_right_panel.setStyleSheet(u"color: rgb(0, 0, 0);")
        self.verticalLayout_2 = QVBoxLayout(self.widget_right_panel)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget = QWidget(self.widget_right_panel)
        self.widget.setObjectName(u"widget")
        self.horizontalLayout = QHBoxLayout(self.widget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnLessons = QPushButton(self.widget)
        self.btnLessons.setObjectName(u"btnLessons")
        self.btnLessons.setMinimumSize(QSize(131, 90))
        self.btnLessons.setMaximumSize(QSize(131, 90))
        self.btnLessons.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnLessons.setStyleSheet(u"#btnLessons {\n"
"	border-image: url(:/Images/Images/btnLessonsInactive.png);\n"
"}\n"
"#btnLessons:hover {\n"
"	border-image: url(:/Images/Images/btnLessonsGlow.png) 0 0 0 0 stretch;\n"
"}\n"
"#btnLessons:checked { \n"
"	border-image: url(:/Images/Images/btnLessons.png) 0 0 0 0 stretch; \n"
"}\n"
"")

        self.horizontalLayout.addWidget(self.btnLessons)

        self.btnQuiz = QPushButton(self.widget)
        self.btnQuiz.setObjectName(u"btnQuiz")
        self.btnQuiz.setMinimumSize(QSize(131, 90))
        self.btnQuiz.setMaximumSize(QSize(131, 90))
        self.btnQuiz.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnQuiz.setStyleSheet(u"#btnQuiz {\n"
"	border-image: url(:/Images/Images/btnQuizInactive.png) 0 0 0 stretch stretch;\n"
"}\n"
"#btnQuiz:hover {\n"
"	border-image: url(:/Images/Images/btnQuizGlow.png) 0 0 0 stretch stretch;\n"
"}\n"
"#btnQuiz:checked { \n"
"	border-image: url(:/Images/Images/btnQuiz.png) 0 0 0 stretch stretch;\n"
"}\n"
"")

        self.horizontalLayout.addWidget(self.btnQuiz)

        self.btnExercise = QPushButton(self.widget)
        self.btnExercise.setObjectName(u"btnExercise")
        self.btnExercise.setMinimumSize(QSize(131, 90))
        self.btnExercise.setMaximumSize(QSize(131, 90))
        self.btnExercise.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnExercise.setStyleSheet(u"#btnExercise {\n"
"	border-image: url(:/Images/Images/btnExercisesInactive.png);\n"
"}\n"
"#btnExercise:hover {\n"
"	border-image: url(:/Images/Images/btnExercisesGlow.png);\n"
"}\n"
"#btnExercise:checked { \n"
"	border-image: url(:/Images/Images/btnExercises.png);\n"
"}\n"
"")

        self.horizontalLayout.addWidget(self.btnExercise)

        self.btnScores = QPushButton(self.widget)
        self.btnScores.setObjectName(u"btnScores")
        self.btnScores.setMinimumSize(QSize(131, 90))
        self.btnScores.setMaximumSize(QSize(131, 90))
        self.btnScores.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnScores.setStyleSheet(u"#btnScores {\n"
"	border-image: url(:/Images/Images/btnScoresInactive.png);\n"
"}\n"
"#btnScores:hover {\n"
"	border-image: url(:/Images/Images/btnScoresGlow.png);\n"
"}\n"
"#btnScores:checked {\n"
"	border-image: url(:/Images/Images/btnScores.png);\n"
"}\n"
"")

        self.horizontalLayout.addWidget(self.btnScores)

        self.btnGames = QPushButton(self.widget)
        self.btnGames.setObjectName(u"btnGames")
        self.btnGames.setMinimumSize(QSize(131, 90))
        self.btnGames.setMaximumSize(QSize(131, 90))
        self.btnGames.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnGames.setStyleSheet(u"#btnGames {\n"
"	border-image: url(:/Images/Images/buttonGamesInactive.png);\n"
"}\n"
"#btnGames:hover {\n"
"	border-image: url(:/Images/Images/buttonGamesGlow.png);\n"
"}\n"
"#btnGames:checked {\n"
"	border-image: url(:/Images/Images/buttonGames.png);\n"
"}\n"
"")

        self.horizontalLayout.addWidget(self.btnGames)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer)


        self.verticalLayout_2.addWidget(self.widget)

        self.stackedWidget = QStackedWidget(self.widget_right_panel)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.stackedWidget.setStyleSheet(u"#stackedWidget {\n"
"	background-color: #654c5b;\n"
"	border-radius: 20px;\n"
"}")
        self.pageLessons = QWidget()
        self.pageLessons.setObjectName(u"pageLessons")
        self.pageLessons.setStyleSheet(u"border-radius: 20px; background-color: transparent;")
        self.verticalLayout_3 = QVBoxLayout(self.pageLessons)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.scrollArea = QScrollArea(self.pageLessons)
        self.scrollArea.setObjectName(u"scrollArea")
        self.scrollArea.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"#scrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"#scrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"#scrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea.setWidgetResizable(True)
        self.scrollArea.setAlignment(Qt.AlignCenter)
        self.lessonWidget = QWidget()
        self.lessonWidget.setObjectName(u"lessonWidget")
        self.lessonWidget.setGeometry(QRect(0, 0, 1038, 637))
        self.lessonWidget.setStyleSheet(u"#scrollAreaWidgetContents_2 { background-color: transparent; }")
        self.verticalLayout_5 = QVBoxLayout(self.lessonWidget)
        self.verticalLayout_5.setSpacing(8)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.scrollArea.setWidget(self.lessonWidget)

        self.verticalLayout_3.addWidget(self.scrollArea)

        self.stackedWidget.addWidget(self.pageLessons)
        self.pageQuiz = QWidget()
        self.pageQuiz.setObjectName(u"pageQuiz")
        self.pageQuiz.setStyleSheet(u"background: transparent;")
        self.verticalLayout_12 = QVBoxLayout(self.pageQuiz)
        self.verticalLayout_12.setSpacing(0)
        self.verticalLayout_12.setObjectName(u"verticalLayout_12")
        self.verticalLayout_12.setContentsMargins(0, 0, 0, 0)
        self.frame_4 = QFrame(self.pageQuiz)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setStyleSheet(u"background: transparent;")
        self.frame_4.setFrameShape(QFrame.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.tabWidget_quiz = QTabWidget(self.frame_4)
        self.tabWidget_quiz.setObjectName(u"tabWidget_quiz")
        self.tabWidget_quiz.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.tabWidget_quiz.setStyleSheet(u"/* Container Frame */\n"
"QTabWidget::pane {\n"
"	border: 1px solid #4a3743;\n"
"	top: -1px; /* Align pane seam with tab bar */\n"
"	background-color: #654c5b;\n"
"}\n"
"\n"
"/* Tab Bar Placement */\n"
"QTabBar::tab {\n"
"    background-color: #503b47;\n"
"    color: #e0d8dc;\n"
"    padding: 8px 16px;\n"
"    margin-right: 4px;\n"
"    border-top-left-radius: 20px;\n"
"    border-top-right-radius: 20px;\n"
"    border: 1px solid #4a3743;\n"
"    border-bottom: none;\n"
"	width: 200px;\n"
"}\n"
"\n"
"/* Hovered Tab */\n"
"QTabBar::tab:hover {\n"
"    background-color: #5a4351;\n"
"    color: #ffffff;\n"
"}\n"
"\n"
"/* Active Selected Tab */\n"
"QTabBar::tab:selected {\n"
"    background-color: #654c5b; /* Matches pane background */\n"
"    color: #ffffff;\n"
"    font-weight: bold;\n"
"    border-bottom: 1px solid #654c5b; /* Merges tab into the pane seamlessly */\n"
"}")
        self.tabWidget_quiz.setTabPosition(QTabWidget.North)
        self.tabWidget_quiz.setTabShape(QTabWidget.Rounded)
        self.tabWidget_quiz.setIconSize(QSize(30, 30))
        self.tab = QWidget()
        self.tab.setObjectName(u"tab")
        self.verticalLayout_20 = QVBoxLayout(self.tab)
        self.verticalLayout_20.setObjectName(u"verticalLayout_20")
        self.scrollArea_id = QScrollArea(self.tab)
        self.scrollArea_id.setObjectName(u"scrollArea_id")
        self.scrollArea_id.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"QScrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"QScrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"QScrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea_id.setWidgetResizable(True)
        self.scrollAreaWidgetContents = QWidget()
        self.scrollAreaWidgetContents.setObjectName(u"scrollAreaWidgetContents")
        self.scrollAreaWidgetContents.setGeometry(QRect(0, 0, 72, 18))
        self.verticalLayout_7 = QVBoxLayout(self.scrollAreaWidgetContents)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.scrollArea_id.setWidget(self.scrollAreaWidgetContents)

        self.verticalLayout_20.addWidget(self.scrollArea_id)

        self.tabWidget_quiz.addTab(self.tab, "")
        self.tab_2 = QWidget()
        self.tab_2.setObjectName(u"tab_2")
        self.verticalLayout_21 = QVBoxLayout(self.tab_2)
        self.verticalLayout_21.setObjectName(u"verticalLayout_21")
        self.scrollArea_mc = QScrollArea(self.tab_2)
        self.scrollArea_mc.setObjectName(u"scrollArea_mc")
        self.scrollArea_mc.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"QScrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"QScrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"QScrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea_mc.setWidgetResizable(True)
        self.scrollAreaWidgetContents_2 = QWidget()
        self.scrollAreaWidgetContents_2.setObjectName(u"scrollAreaWidgetContents_2")
        self.scrollAreaWidgetContents_2.setGeometry(QRect(0, 0, 72, 18))
        self.verticalLayout_8 = QVBoxLayout(self.scrollAreaWidgetContents_2)
        self.verticalLayout_8.setObjectName(u"verticalLayout_8")
        self.scrollArea_mc.setWidget(self.scrollAreaWidgetContents_2)

        self.verticalLayout_21.addWidget(self.scrollArea_mc)

        self.tabWidget_quiz.addTab(self.tab_2, "")
        self.tab_3 = QWidget()
        self.tab_3.setObjectName(u"tab_3")
        self.verticalLayout_22 = QVBoxLayout(self.tab_3)
        self.verticalLayout_22.setObjectName(u"verticalLayout_22")
        self.scrollArea_tf = QScrollArea(self.tab_3)
        self.scrollArea_tf.setObjectName(u"scrollArea_tf")
        self.scrollArea_tf.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"QScrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"QScrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"QScrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea_tf.setWidgetResizable(True)
        self.scrollAreaWidgetContents_3 = QWidget()
        self.scrollAreaWidgetContents_3.setObjectName(u"scrollAreaWidgetContents_3")
        self.scrollAreaWidgetContents_3.setGeometry(QRect(0, 0, 72, 18))
        self.verticalLayout_9 = QVBoxLayout(self.scrollAreaWidgetContents_3)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.scrollArea_tf.setWidget(self.scrollAreaWidgetContents_3)

        self.verticalLayout_22.addWidget(self.scrollArea_tf)

        self.tabWidget_quiz.addTab(self.tab_3, "")
        self.tab_empty_quiz = QWidget()
        self.tab_empty_quiz.setObjectName(u"tab_empty_quiz")
        self.verticalLayout_10 = QVBoxLayout(self.tab_empty_quiz)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.label_empty_quiz = QLabel(self.tab_empty_quiz)
        self.label_empty_quiz.setObjectName(u"label_empty_quiz")
        self.label_empty_quiz.setStyleSheet(u"font: 25pt \"Biscuit Glitch\"; color: #FFF;")
        self.label_empty_quiz.setAlignment(Qt.AlignCenter)

        self.verticalLayout_10.addWidget(self.label_empty_quiz)

        self.tabWidget_quiz.addTab(self.tab_empty_quiz, "")

        self.horizontalLayout_7.addWidget(self.tabWidget_quiz)


        self.verticalLayout_12.addWidget(self.frame_4)

        self.frame_5 = QFrame(self.pageQuiz)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setStyleSheet(u"background: transparent;")
        self.frame_5.setFrameShape(QFrame.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_8.addItem(self.horizontalSpacer_6)

        self.btnSubmitQuiz = QPushButton(self.frame_5)
        self.btnSubmitQuiz.setObjectName(u"btnSubmitQuiz")
        self.btnSubmitQuiz.setMinimumSize(QSize(100, 50))
        self.btnSubmitQuiz.setMaximumSize(QSize(100, 50))
        self.btnSubmitQuiz.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnSubmitQuiz.setStyleSheet(u"#btnSubmitQuiz { border-image: url(:/Images/Images/rightArrowWood.png); font: 12pt \"Kissy Hugs\"; color: rgb(255, 255, 255); }\n"
"#btnSubmitQuiz:hover { border-image: url(:/Images/Images/rightArrowWoodGlow.png); }")

        self.horizontalLayout_8.addWidget(self.btnSubmitQuiz)


        self.verticalLayout_12.addWidget(self.frame_5)

        self.stackedWidget.addWidget(self.pageQuiz)
        self.page_quiz_results = QWidget()
        self.page_quiz_results.setObjectName(u"page_quiz_results")
        self.page_quiz_results.setStyleSheet(u"background: transparent;")
        self.verticalLayout_17 = QVBoxLayout(self.page_quiz_results)
        self.verticalLayout_17.setObjectName(u"verticalLayout_17")
        self.widget_9 = QWidget(self.page_quiz_results)
        self.widget_9.setObjectName(u"widget_9")
        self.verticalLayout_18 = QVBoxLayout(self.widget_9)
        self.verticalLayout_18.setObjectName(u"verticalLayout_18")
        self.verticalLayout_18.setContentsMargins(0, 0, 0, 0)
        self.widget_11 = QWidget(self.widget_9)
        self.widget_11.setObjectName(u"widget_11")
        self.widget_11.setStyleSheet(u"")
        self.verticalLayout_16 = QVBoxLayout(self.widget_11)
        self.verticalLayout_16.setObjectName(u"verticalLayout_16")
        self.verticalLayout_16.setContentsMargins(9, 9, 9, 9)
        self.widget_quiz_status = QWidget(self.widget_11)
        self.widget_quiz_status.setObjectName(u"widget_quiz_status")
        self.horizontalLayout_11 = QHBoxLayout(self.widget_quiz_status)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.horizontalLayout_11.setContentsMargins(0, 0, 0, 0)
        self.label_message = QLabel(self.widget_quiz_status)
        self.label_message.setObjectName(u"label_message")
        self.label_message.setStyleSheet(u"font: 30pt \"Biscuit Glitch\"; \n"
"color: rgb(87, 227, 137);")
        self.label_message.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_11.addWidget(self.label_message)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_7)

        self.label_score = QLabel(self.widget_quiz_status)
        self.label_score.setObjectName(u"label_score")
        self.label_score.setStyleSheet(u"font: 25pt \"Biscuit Glitch\"; color: rgb(249, 240, 107);")
        self.label_score.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_11.addWidget(self.label_score)

        self.label_message_2 = QLabel(self.widget_quiz_status)
        self.label_message_2.setObjectName(u"label_message_2")
        self.label_message_2.setStyleSheet(u"font: 25pt \"Biscuit Glitch\"; color: #FFF;")
        self.label_message_2.setAlignment(Qt.AlignCenter)

        self.horizontalLayout_11.addWidget(self.label_message_2)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_11.addItem(self.horizontalSpacer_8)

        self.btn_retake = QPushButton(self.widget_quiz_status)
        self.btn_retake.setObjectName(u"btn_retake")
        self.btn_retake.setMinimumSize(QSize(170, 50))
        self.btn_retake.setMaximumSize(QSize(16777215, 50))
        self.btn_retake.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btn_retake.setStyleSheet(u"#btn_retake {\n"
"	border-image: url(:/Images/Images/button_wood_yellowgreen.png);\n"
"	color: #FFF;\n"
"	font: 16pt \"Biscuit Glitch\";\n"
"	padding: 0px 20px;\n"
"}\n"
"\n"
"#btn_retake:hover {\n"
"	border-image: url(:/Images/Images/button_wood_yellowgreen_glow.png);\n"
"}\n"
"\n"
"#btn_retake:pressed {\n"
"	border-image: url(:/Images/Images/button_wood_yellowgreen.png);\n"
"}")

        self.horizontalLayout_11.addWidget(self.btn_retake)


        self.verticalLayout_16.addWidget(self.widget_quiz_status)


        self.verticalLayout_18.addWidget(self.widget_11)

        self.scrollArea_quiz_answer = QScrollArea(self.widget_9)
        self.scrollArea_quiz_answer.setObjectName(u"scrollArea_quiz_answer")
        self.scrollArea_quiz_answer.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"QScrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"QScrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #574939;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"QScrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea_quiz_answer.setWidgetResizable(True)
        self.scrollArea_quiz_answer.setAlignment(Qt.AlignLeading|Qt.AlignLeft|Qt.AlignTop)
        self.scrollAreaWidgetContents_5 = QWidget()
        self.scrollAreaWidgetContents_5.setObjectName(u"scrollAreaWidgetContents_5")
        self.scrollAreaWidgetContents_5.setGeometry(QRect(0, 0, 100, 30))
        self.verticalLayout_4 = QVBoxLayout(self.scrollAreaWidgetContents_5)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.scrollArea_quiz_answer.setWidget(self.scrollAreaWidgetContents_5)

        self.verticalLayout_18.addWidget(self.scrollArea_quiz_answer)


        self.verticalLayout_17.addWidget(self.widget_9)

        self.stackedWidget.addWidget(self.page_quiz_results)
        self.pageExercise = QWidget()
        self.pageExercise.setObjectName(u"pageExercise")
        self.pageExercise.setStyleSheet(u"background: transparent;")
        self.verticalLayout_11 = QVBoxLayout(self.pageExercise)
        self.verticalLayout_11.setObjectName(u"verticalLayout_11")
        self.label_message_3 = QLabel(self.pageExercise)
        self.label_message_3.setObjectName(u"label_message_3")
        self.label_message_3.setStyleSheet(u"font: 25pt \"Biscuit Glitch\"; color: #FFF;")
        self.label_message_3.setAlignment(Qt.AlignCenter)

        self.verticalLayout_11.addWidget(self.label_message_3)

        self.stackedWidget.addWidget(self.pageExercise)
        self.pageScores = QWidget()
        self.pageScores.setObjectName(u"pageScores")
        self.pageScores.setStyleSheet(u"background: transparent;")
        self.verticalLayout_19 = QVBoxLayout(self.pageScores)
        self.verticalLayout_19.setObjectName(u"verticalLayout_19")
        self.scrollArea_scores = QScrollArea(self.pageScores)
        self.scrollArea_scores.setObjectName(u"scrollArea_scores")
        self.scrollArea_scores.setStyleSheet(u"/* 1. THE MAIN CONTAINER */\n"
"QScrollArea { \n"
"    border: none;\n"
"    border-radius: 20px; \n"
"    background-color: transparent;\n"
"}\n"
"\n"
"/* 2. THE VIEWPORT (Crucial for transparency/backgrounds) */\n"
"QScrollArea QWidget #qt_scrollarea_viewport {\n"
"    background: transparent;\n"
"    border-radius: 20px;\n"
"}\n"
"\n"
"/* 3. VERTICAL SCROLLBAR */\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    width: 10px;\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #7a7a7a;\n"
"    min-height: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 4. HORIZONTAL SCROLLBAR */\n"
"QScrollBar:horizontal {\n"
"    border: none;\n"
"    background: #ffffff;\n"
"    height: 10px; /* Note: height, not width */\n"
"    margin: 0px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
"    background: #7a7a7a;\n"
""
                        "    min-width: 20px;\n"
"    border-radius: 5px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal:hover {\n"
"    background: #9a4076;\n"
"}\n"
"\n"
"/* 5. REMOVE BUTTONS & TRACK BACKGROUNDS */\n"
"/* This handles both horizontal and vertical arrows/tracks */\n"
"QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,\n"
"QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {\n"
"    border: none;\n"
"    background: none;\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical,\n"
"QScrollBar::add-page:horizontal, QScrollBar::sub-page:horizontal {\n"
"    background: none;\n"
"}\n"
"\n"
"/* 6. THE CORNER WIDGET \n"
"   (The small square where both bars meet) */\n"
"QScrollArea QWidget #qt_scrollarea_corner {\n"
"    background: transparent;\n"
"    border: none;\n"
"}")
        self.scrollArea_scores.setWidgetResizable(True)
        self.layout_scores = QWidget()
        self.layout_scores.setObjectName(u"layout_scores")
        self.layout_scores.setGeometry(QRect(0, 0, 333, 58))
        self.gridLayout_3 = QGridLayout(self.layout_scores)
        self.gridLayout_3.setSpacing(8)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.label_empty_scores = QLabel(self.layout_scores)
        self.label_empty_scores.setObjectName(u"label_empty_scores")
        self.label_empty_scores.setStyleSheet(u"font: 25pt \"Biscuit Glitch\"; color: #FFF;")
        self.label_empty_scores.setAlignment(Qt.AlignCenter)

        self.gridLayout_3.addWidget(self.label_empty_scores, 0, 0, 1, 1)

        self.scrollArea_scores.setWidget(self.layout_scores)

        self.verticalLayout_19.addWidget(self.scrollArea_scores)

        self.stackedWidget.addWidget(self.pageScores)
        self.pageGames = QWidget()
        self.pageGames.setObjectName(u"pageGames")
        self.pageGames.setStyleSheet(u"background: transparent;")
        self.horizontalLayout_6 = QHBoxLayout(self.pageGames)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.widget_6 = QWidget(self.pageGames)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setCursor(QCursor(Qt.CursorShape.ArrowCursor))
        self.widget_6.setStyleSheet(u"#widget_6 { background-color: transparent; border-radius: 20px; border-image: url(:/Images/Images/reef2.jpg) 0 0 stretch stretch; }")
        self.gridLayout = QGridLayout(self.widget_6)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.btnColors = QPushButton(self.widget_6)
        self.btnColors.setObjectName(u"btnColors")
        self.btnColors.setMinimumSize(QSize(100, 100))
        self.btnColors.setMaximumSize(QSize(100, 100))
        self.btnColors.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnColors.setStyleSheet(u"#btnColors { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Colors.png); }\n"
"#btnColors:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnColors.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnColors, 2, 0, 1, 1)

        self.btnAddition = QPushButton(self.widget_6)
        self.btnAddition.setObjectName(u"btnAddition")
        self.btnAddition.setMinimumSize(QSize(100, 100))
        self.btnAddition.setMaximumSize(QSize(100, 100))
        self.btnAddition.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnAddition.setStyleSheet(u"#btnAddition { border; none; background-color: transparent; border-radius: 10px; border-image: url(:/Images/Images/Addition.png); }\n"
"#btnAddition:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnAddition.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnAddition, 0, 0, 1, 1)

        self.btnMultiplication = QPushButton(self.widget_6)
        self.btnMultiplication.setObjectName(u"btnMultiplication")
        self.btnMultiplication.setMinimumSize(QSize(100, 100))
        self.btnMultiplication.setMaximumSize(QSize(100, 100))
        self.btnMultiplication.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnMultiplication.setStyleSheet(u"#btnMultiplication { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Multiplication.png); }\n"
"#btnMultiplication:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnMultiplication.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnMultiplication, 0, 2, 1, 1)

        self.btnShapes = QPushButton(self.widget_6)
        self.btnShapes.setObjectName(u"btnShapes")
        self.btnShapes.setMinimumSize(QSize(100, 100))
        self.btnShapes.setMaximumSize(QSize(100, 100))
        self.btnShapes.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnShapes.setStyleSheet(u"#btnShapes { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Shapes.png); }\n"
"#btnShapes:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnShapes.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnShapes, 1, 2, 1, 1)

        self.btnDivision = QPushButton(self.widget_6)
        self.btnDivision.setObjectName(u"btnDivision")
        self.btnDivision.setMinimumSize(QSize(100, 100))
        self.btnDivision.setMaximumSize(QSize(100, 100))
        self.btnDivision.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnDivision.setStyleSheet(u"#btnDivision { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Division.png); }\n"
"#btnDivision:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnDivision.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnDivision, 1, 0, 1, 1)

        self.btnFraction = QPushButton(self.widget_6)
        self.btnFraction.setObjectName(u"btnFraction")
        self.btnFraction.setMinimumSize(QSize(100, 100))
        self.btnFraction.setMaximumSize(QSize(100, 100))
        self.btnFraction.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnFraction.setStyleSheet(u"#btnFraction { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/fraction.png); }\n"
"#btnFraction:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnFraction.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnFraction, 1, 1, 1, 1)

        self.btnSubtraction = QPushButton(self.widget_6)
        self.btnSubtraction.setObjectName(u"btnSubtraction")
        self.btnSubtraction.setMinimumSize(QSize(100, 100))
        self.btnSubtraction.setMaximumSize(QSize(100, 100))
        self.btnSubtraction.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnSubtraction.setStyleSheet(u"#btnSubtraction { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Subtraction.png); }\n"
"#btnSubtraction:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnSubtraction.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnSubtraction, 0, 1, 1, 1)

        self.btnTime = QPushButton(self.widget_6)
        self.btnTime.setObjectName(u"btnTime")
        self.btnTime.setMinimumSize(QSize(100, 100))
        self.btnTime.setMaximumSize(QSize(100, 100))
        self.btnTime.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))
        self.btnTime.setStyleSheet(u"#btnTime { border; none; background: transparent; border-radius: 10px; border-image: url(:/Images/Images/Time.png); }\n"
"#btnTime:hover { background-color: rgba(249, 240, 107, 0.5); }")
        self.btnTime.setIconSize(QSize(100, 100))

        self.gridLayout.addWidget(self.btnTime, 2, 1, 1, 1)


        self.horizontalLayout_6.addWidget(self.widget_6)

        self.stackedWidget.addWidget(self.pageGames)

        self.verticalLayout_2.addWidget(self.stackedWidget)


        self.horizontalLayout_3.addWidget(self.widget_right_panel)


        self.verticalLayout_6.addWidget(self.widget_2)

        FormHome.setCentralWidget(self.centralwidget)

        self.retranslateUi(FormHome)

        self.stackedWidget.setCurrentIndex(0)
        self.tabWidget_quiz.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(FormHome)
    # setupUi

    def retranslateUi(self, FormHome):
        FormHome.setWindowTitle(QCoreApplication.translate("FormHome", u"Home", None))
        self.label_gradingperiod.setText(QCoreApplication.translate("FormHome", u"Grading Period", None))
        self.label_gradingperiod_2.setText(QCoreApplication.translate("FormHome", u"Computer-Aided Instructions System in Mathematics for the Grade 1 Students of La Camelle School", None))
        self.btnMinimize.setText("")
        self.btnMaximize.setText("")
        self.btnClose.setText("")
        self.label_profilePic.setText("")
        self.label_firstname.setText(QCoreApplication.translate("FormHome", u"Phineas", None))
        self.label_lastname.setText(QCoreApplication.translate("FormHome", u"Flynn", None))
        self.label_studentId.setText(QCoreApplication.translate("FormHome", u"2026-0001-STU", None))
        self.label_sectionName.setText(QCoreApplication.translate("FormHome", u"Honesty", None))
#if QT_CONFIG(tooltip)
        self.btnSound.setToolTip(QCoreApplication.translate("FormHome", u"Background Music", None))
#endif // QT_CONFIG(tooltip)
        self.btnSound.setText("")
        self.btnQuit.setText("")
        self.btnLessons.setText("")
        self.btnQuiz.setText("")
        self.btnExercise.setText("")
        self.btnScores.setText("")
        self.btnGames.setText("")
        self.tabWidget_quiz.setTabText(self.tabWidget_quiz.indexOf(self.tab), QCoreApplication.translate("FormHome", u"Indentification", None))
        self.tabWidget_quiz.setTabText(self.tabWidget_quiz.indexOf(self.tab_2), QCoreApplication.translate("FormHome", u"Multiple Choice", None))
        self.tabWidget_quiz.setTabText(self.tabWidget_quiz.indexOf(self.tab_3), QCoreApplication.translate("FormHome", u"True or False", None))
        self.label_empty_quiz.setText(QCoreApplication.translate("FormHome", u"No available quiz.", None))
        self.tabWidget_quiz.setTabText(self.tabWidget_quiz.indexOf(self.tab_empty_quiz), "")
        self.btnSubmitQuiz.setText(QCoreApplication.translate("FormHome", u"Submit", None))
        self.label_message.setText(QCoreApplication.translate("FormHome", u"QUIZ COMPLETED!", None))
        self.label_score.setText(QCoreApplication.translate("FormHome", u"0/0", None))
        self.label_message_2.setText(QCoreApplication.translate("FormHome", u"questions correct", None))
        self.btn_retake.setText(QCoreApplication.translate("FormHome", u"Try again", None))
        self.label_message_3.setText(QCoreApplication.translate("FormHome", u"Exercise Page", None))
        self.label_empty_scores.setText(QCoreApplication.translate("FormHome", u"No scores available.", None))
        self.btnColors.setText("")
        self.btnAddition.setText("")
        self.btnMultiplication.setText("")
        self.btnShapes.setText("")
        self.btnDivision.setText("")
        self.btnFraction.setText("")
        self.btnSubtraction.setText("")
        self.btnTime.setText("")
    # retranslateUi

