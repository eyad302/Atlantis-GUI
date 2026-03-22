# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.10.2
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
from PySide6.QtWidgets import (QApplication, QCheckBox, QComboBox, QFrame,
    QGridLayout, QGroupBox, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QStackedWidget, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1423, 1003)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.centralwidget.setStyleSheet(u"/* ===== GLOBAL ===== */\n"
"QWidget {\n"
"    background-color: #081612;   /* super dark green */\n"
"    color: #e4f2ec;\n"
"    font-family: Segoe UI;\n"
"    font-size: 10pt;\n"
"}\n"
"\n"
"/* ===== MAIN WINDOW ===== */\n"
"QMainWindow {\n"
"    background-color: #081612;\n"
"}\n"
"\n"
"/* ===== FRAMES / PANELS ===== */\n"
"QFrame {\n"
"    background-color: #0e211b;\n"
"    border: 1px solid #1f3f35;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"/* ===== LABELS ===== */\n"
"QLabel {\n"
"    color: #e4f2ec;\n"
"}\n"
"\n"
"/* Title */\n"
"QLabel#Title {\n"
"    font-size: 28pt;\n"
"    font-weight: bold;\n"
"    color: #6fd1b2;\n"
"}\n"
"\n"
"/* ===== BUTTONS ===== */\n"
"QPushButton {\n"
"    background-color: #123028;\n"
"    border: 1px solid #2e6b5a;\n"
"    border-radius: 5px;\n"
"    padding: 6px 12px;\n"
"    color: #eaf7f2;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #184036;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #0d241e;\n"
"}\n"
"\n"
"/* Shutdown (simple, not"
                        " flashy) */\n"
"QPushButton#ShutDownButton {\n"
"    background-color: #3a1414;\n"
"    border: 1px solid #8a2c2c;\n"
"}\n"
"QPushButton#ShutDownButton:hover {\n"
"    \n"
"	\n"
"	background-color: rgb(170, 64, 57);\n"
"}\n"
"/* ===== CHECKBOX ===== */\n"
"QCheckBox {\n"
"    spacing: 6px;\n"
"}\n"
"\n"
"QCheckBox::indicator {\n"
"    width: 14px;\n"
"    height: 14px;\n"
"    border: 1px solid #2e6b5a;\n"
"    background-color: #081612;\n"
"}\n"
"\n"
"QCheckBox::indicator:checked {\n"
"    background-color: #2e6b5a;\n"
"}\n"
"\n"
"/* ===== COMBO BOX ===== */\n"
"QComboBox {\n"
"    background-color: #0e211b;\n"
"    border: 1px solid #2e6b5a;\n"
"    border-radius: 4px;\n"
"    padding: 4px 6px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #0e211b;\n"
"    selection-background-color: #2e6b5a;\n"
"    color: #eaf7f2;\n"
"}\n"
"\n"
"/* ===== STACKED WIDGET ===== */\n"
"QStackedWidget {\n"
"    background-color: #081612;\n"
"}\n"
"")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.topFrame = QFrame(self.centralwidget)
        self.topFrame.setObjectName(u"topFrame")
        self.topFrame.setMaximumSize(QSize(16777215, 50))
        self.topFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.topFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.topFrame)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.frame_3 = QFrame(self.topFrame)
        self.frame_3.setObjectName(u"frame_3")
        self.frame_3.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_3.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_19 = QHBoxLayout(self.frame_3)
        self.horizontalLayout_19.setSpacing(0)
        self.horizontalLayout_19.setObjectName(u"horizontalLayout_19")
        self.horizontalLayout_19.setContentsMargins(0, 0, 0, 0)
        self.Cam1 = QCheckBox(self.frame_3)
        self.Cam1.setObjectName(u"Cam1")
        font = QFont()
        font.setFamilies([u"Segoe UI"])
        font.setPointSize(10)
        self.Cam1.setFont(font)

        self.horizontalLayout_19.addWidget(self.Cam1)

        self.Cam2 = QCheckBox(self.frame_3)
        self.Cam2.setObjectName(u"Cam2")
        self.Cam2.setFont(font)

        self.horizontalLayout_19.addWidget(self.Cam2)

        self.Cam4 = QCheckBox(self.frame_3)
        self.Cam4.setObjectName(u"Cam4")
        self.Cam4.setFont(font)

        self.horizontalLayout_19.addWidget(self.Cam4)

        self.Cam3 = QCheckBox(self.frame_3)
        self.Cam3.setObjectName(u"Cam3")
        self.Cam3.setFont(font)

        self.horizontalLayout_19.addWidget(self.Cam3)


        self.horizontalLayout.addWidget(self.frame_3)

        self.TitleFrame = QFrame(self.topFrame)
        self.TitleFrame.setObjectName(u"TitleFrame")
        self.TitleFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.TitleFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.TitleFrame)
        self.horizontalLayout_3.setSpacing(0)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.Title = QLabel(self.TitleFrame)
        self.Title.setObjectName(u"Title")
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(28)
        font1.setBold(True)
        self.Title.setFont(font1)
        self.Title.setLineWidth(0)

        self.horizontalLayout_3.addWidget(self.Title, 0, Qt.AlignmentFlag.AlignHCenter)


        self.horizontalLayout.addWidget(self.TitleFrame)

        self.TopRightFrame = QFrame(self.topFrame)
        self.TopRightFrame.setObjectName(u"TopRightFrame")
        self.TopRightFrame.setStyleSheet(u"")
        self.TopRightFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.TopRightFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.TopRightFrame)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_22 = QLabel(self.TopRightFrame)
        self.label_22.setObjectName(u"label_22")
        self.label_22.setMinimumSize(QSize(15, 0))
        self.label_22.setMaximumSize(QSize(15, 15))
        self.label_22.setStyleSheet(u"background-color: rgb(43, 43, 43);\n"
"border-raduis:7px;")

        self.horizontalLayout_2.addWidget(self.label_22)

        self.label_23 = QLabel(self.TopRightFrame)
        self.label_23.setObjectName(u"label_23")
        self.label_23.setMaximumSize(QSize(15, 15))
        self.label_23.setStyleSheet(u"background-color: rgb(43, 43, 43);\n"
"border-raduis:7px;")

        self.horizontalLayout_2.addWidget(self.label_23)

        self.StutusLabel = QLabel(self.TopRightFrame)
        self.StutusLabel.setObjectName(u"StutusLabel")
        self.StutusLabel.setMaximumSize(QSize(15, 15))
        self.StutusLabel.setStyleSheet(u"background-color: rgb(43, 43, 43);\n"
"border-raduis:7px;")

        self.horizontalLayout_2.addWidget(self.StutusLabel)

        self.ShutDownButton = QPushButton(self.TopRightFrame)
        self.ShutDownButton.setObjectName(u"ShutDownButton")
        self.ShutDownButton.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_2.addWidget(self.ShutDownButton)


        self.horizontalLayout.addWidget(self.TopRightFrame)


        self.verticalLayout.addWidget(self.topFrame)

        self.MainFrame = QFrame(self.centralwidget)
        self.MainFrame.setObjectName(u"MainFrame")
        self.MainFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.MainFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.MainFrame.setLineWidth(0)
        self.horizontalLayout_4 = QHBoxLayout(self.MainFrame)
        self.horizontalLayout_4.setSpacing(0)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.leftFrame = QFrame(self.MainFrame)
        self.leftFrame.setObjectName(u"leftFrame")
        self.leftFrame.setMinimumSize(QSize(150, 300))
        self.leftFrame.setMaximumSize(QSize(150, 16777215))
        self.leftFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.leftFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.leftFrame.setLineWidth(0)
        self.verticalLayout_5 = QVBoxLayout(self.leftFrame)
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.Home_btn = QPushButton(self.leftFrame)
        self.Home_btn.setObjectName(u"Home_btn")
        font2 = QFont()
        font2.setFamilies([u"Segoe UI"])
        font2.setPointSize(10)
        font2.setBold(True)
        self.Home_btn.setFont(font2)

        self.verticalLayout_5.addWidget(self.Home_btn)

        self.horizontalSpacer_3 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_3)

        self.SettingsButton = QPushButton(self.leftFrame)
        self.SettingsButton.setObjectName(u"SettingsButton")
        self.SettingsButton.setFont(font2)

        self.verticalLayout_5.addWidget(self.SettingsButton)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer)

        self.CamsButton = QPushButton(self.leftFrame)
        self.CamsButton.setObjectName(u"CamsButton")
        self.CamsButton.setFont(font2)

        self.verticalLayout_5.addWidget(self.CamsButton)

        self.horizontalSpacer_2 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_2)

        self.Arm_btn = QPushButton(self.leftFrame)
        self.Arm_btn.setObjectName(u"Arm_btn")
        self.Arm_btn.setFont(font2)

        self.verticalLayout_5.addWidget(self.Arm_btn)

        self.horizontalSpacer_4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_4)

        self.Dis_Arm_btn = QPushButton(self.leftFrame)
        self.Dis_Arm_btn.setObjectName(u"Dis_Arm_btn")
        self.Dis_Arm_btn.setFont(font2)

        self.verticalLayout_5.addWidget(self.Dis_Arm_btn)

        self.horizontalSpacer_8 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_8)

        self.Standby = QLabel(self.leftFrame)
        self.Standby.setObjectName(u"Standby")
        self.Standby.setFont(font2)
        self.Standby.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_5.addWidget(self.Standby)

        self.horizontalSpacer_7 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_7)

        self.pilot_btn = QPushButton(self.leftFrame)
        self.pilot_btn.setObjectName(u"pilot_btn")
        self.pilot_btn.setFont(font2)

        self.verticalLayout_5.addWidget(self.pilot_btn)

        self.horizontalSpacer_5 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_5)

        self.c_pilot_btn = QPushButton(self.leftFrame)
        self.c_pilot_btn.setObjectName(u"c_pilot_btn")
        self.c_pilot_btn.setFont(font2)

        self.verticalLayout_5.addWidget(self.c_pilot_btn)

        self.horizontalSpacer_6 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.verticalLayout_5.addItem(self.horizontalSpacer_6)

        self.pushButton = QPushButton(self.leftFrame)
        self.pushButton.setObjectName(u"pushButton")
        self.pushButton.setFont(font2)

        self.verticalLayout_5.addWidget(self.pushButton)

        self.groupBox = QGroupBox(self.leftFrame)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 300))
        self.groupBox.setMaximumSize(QSize(16777215, 300))
        self.groupBox.setStyleSheet(u"")
        self.verticalLayout_4 = QVBoxLayout(self.groupBox)
        self.verticalLayout_4.setSpacing(0)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.depth = QLabel(self.groupBox)
        self.depth.setObjectName(u"depth")

        self.verticalLayout_4.addWidget(self.depth)

        self.volt = QLabel(self.groupBox)
        self.volt.setObjectName(u"volt")

        self.verticalLayout_4.addWidget(self.volt)

        self.current = QLabel(self.groupBox)
        self.current.setObjectName(u"current")

        self.verticalLayout_4.addWidget(self.current)

        self.mode = QLabel(self.groupBox)
        self.mode.setObjectName(u"mode")

        self.verticalLayout_4.addWidget(self.mode)

        self.temp = QLabel(self.groupBox)
        self.temp.setObjectName(u"temp")

        self.verticalLayout_4.addWidget(self.temp)


        self.verticalLayout_5.addWidget(self.groupBox)


        self.horizontalLayout_4.addWidget(self.leftFrame)

        self.camsframe = QFrame(self.MainFrame)
        self.camsframe.setObjectName(u"camsframe")
        self.camsframe.setMinimumSize(QSize(820, 0))
        self.camsframe.setMaximumSize(QSize(16777215, 16777215))
        self.camsframe.setFrameShape(QFrame.Shape.StyledPanel)
        self.camsframe.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.camsframe)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.stackedWidget = QStackedWidget(self.camsframe)
        self.stackedWidget.setObjectName(u"stackedWidget")
        self.camspage = QWidget()
        self.camspage.setObjectName(u"camspage")
        self.verticalLayout_3 = QVBoxLayout(self.camspage)
        self.verticalLayout_3.setSpacing(0)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.UpCamsFrame = QFrame(self.camspage)
        self.UpCamsFrame.setObjectName(u"UpCamsFrame")
        self.UpCamsFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.UpCamsFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.UpCamsFrame.setLineWidth(0)
        self.horizontalLayout_6 = QHBoxLayout(self.UpCamsFrame)
        self.horizontalLayout_6.setSpacing(0)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.Cam1Frame = QFrame(self.UpCamsFrame)
        self.Cam1Frame.setObjectName(u"Cam1Frame")
        self.Cam1Frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam1Frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_7 = QVBoxLayout(self.Cam1Frame)
        self.verticalLayout_7.setSpacing(0)
        self.verticalLayout_7.setObjectName(u"verticalLayout_7")
        self.verticalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.Cam1Label = QLabel(self.Cam1Frame)
        self.Cam1Label.setObjectName(u"Cam1Label")
        self.Cam1Label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_7.addWidget(self.Cam1Label)


        self.horizontalLayout_6.addWidget(self.Cam1Frame)


        self.verticalLayout_3.addWidget(self.UpCamsFrame)

        self.DownCamsFrame = QFrame(self.camspage)
        self.DownCamsFrame.setObjectName(u"DownCamsFrame")
        self.DownCamsFrame.setFrameShape(QFrame.Shape.NoFrame)
        self.DownCamsFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.DownCamsFrame.setLineWidth(0)
        self.horizontalLayout_5 = QHBoxLayout(self.DownCamsFrame)
        self.horizontalLayout_5.setSpacing(0)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.Cam3Frame = QFrame(self.DownCamsFrame)
        self.Cam3Frame.setObjectName(u"Cam3Frame")
        self.Cam3Frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam3Frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_9 = QVBoxLayout(self.Cam3Frame)
        self.verticalLayout_9.setSpacing(0)
        self.verticalLayout_9.setObjectName(u"verticalLayout_9")
        self.verticalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.Cam3Label = QLabel(self.Cam3Frame)
        self.Cam3Label.setObjectName(u"Cam3Label")
        self.Cam3Label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_9.addWidget(self.Cam3Label)


        self.horizontalLayout_5.addWidget(self.Cam3Frame)

        self.Cam4Frame = QFrame(self.DownCamsFrame)
        self.Cam4Frame.setObjectName(u"Cam4Frame")
        self.Cam4Frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam4Frame.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_10 = QVBoxLayout(self.Cam4Frame)
        self.verticalLayout_10.setSpacing(0)
        self.verticalLayout_10.setObjectName(u"verticalLayout_10")
        self.verticalLayout_10.setContentsMargins(0, 0, 0, 0)
        self.Cam4Label = QLabel(self.Cam4Frame)
        self.Cam4Label.setObjectName(u"Cam4Label")
        self.Cam4Label.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_10.addWidget(self.Cam4Label)


        self.horizontalLayout_5.addWidget(self.Cam4Frame)


        self.verticalLayout_3.addWidget(self.DownCamsFrame)

        self.stackedWidget.addWidget(self.camspage)
        self.Cam1FullPage = QWidget()
        self.Cam1FullPage.setObjectName(u"Cam1FullPage")
        self.gridLayout = QGridLayout(self.Cam1FullPage)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.Cam1FullFrame = QFrame(self.Cam1FullPage)
        self.Cam1FullFrame.setObjectName(u"Cam1FullFrame")
        self.Cam1FullFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam1FullFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_2 = QGridLayout(self.Cam1FullFrame)
        self.gridLayout_2.setSpacing(0)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.Cam1Frame_2 = QFrame(self.Cam1FullFrame)
        self.Cam1Frame_2.setObjectName(u"Cam1Frame_2")
        self.Cam1Frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam1Frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_20 = QHBoxLayout(self.Cam1Frame_2)
        self.horizontalLayout_20.setSpacing(0)
        self.horizontalLayout_20.setObjectName(u"horizontalLayout_20")
        self.horizontalLayout_20.setContentsMargins(0, 0, 0, 0)
        self.Cam1FullLabel = QLabel(self.Cam1Frame_2)
        self.Cam1FullLabel.setObjectName(u"Cam1FullLabel")

        self.horizontalLayout_20.addWidget(self.Cam1FullLabel)


        self.gridLayout_2.addWidget(self.Cam1Frame_2, 0, 0, 1, 1)


        self.gridLayout.addWidget(self.Cam1FullFrame, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Cam1FullPage)
        self.Cam2FullPage = QWidget()
        self.Cam2FullPage.setObjectName(u"Cam2FullPage")
        self.gridLayout_3 = QGridLayout(self.Cam2FullPage)
        self.gridLayout_3.setSpacing(0)
        self.gridLayout_3.setObjectName(u"gridLayout_3")
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.Cam2FullFrame = QFrame(self.Cam2FullPage)
        self.Cam2FullFrame.setObjectName(u"Cam2FullFrame")
        self.Cam2FullFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam2FullFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_4 = QGridLayout(self.Cam2FullFrame)
        self.gridLayout_4.setObjectName(u"gridLayout_4")
        self.frame_12 = QFrame(self.Cam2FullFrame)
        self.frame_12.setObjectName(u"frame_12")
        self.frame_12.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_12.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_21 = QHBoxLayout(self.frame_12)
        self.horizontalLayout_21.setSpacing(0)
        self.horizontalLayout_21.setObjectName(u"horizontalLayout_21")
        self.horizontalLayout_21.setContentsMargins(0, 0, 0, 0)
        self.Cam2FullLabel = QLabel(self.frame_12)
        self.Cam2FullLabel.setObjectName(u"Cam2FullLabel")

        self.horizontalLayout_21.addWidget(self.Cam2FullLabel)


        self.gridLayout_4.addWidget(self.frame_12, 0, 0, 1, 1)


        self.gridLayout_3.addWidget(self.Cam2FullFrame, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Cam2FullPage)
        self.Cam3FullPage = QWidget()
        self.Cam3FullPage.setObjectName(u"Cam3FullPage")
        self.gridLayout_5 = QGridLayout(self.Cam3FullPage)
        self.gridLayout_5.setSpacing(0)
        self.gridLayout_5.setObjectName(u"gridLayout_5")
        self.gridLayout_5.setContentsMargins(0, 0, 0, 0)
        self.Cam3FullFrame = QFrame(self.Cam3FullPage)
        self.Cam3FullFrame.setObjectName(u"Cam3FullFrame")
        self.Cam3FullFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam3FullFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_6 = QGridLayout(self.Cam3FullFrame)
        self.gridLayout_6.setSpacing(0)
        self.gridLayout_6.setObjectName(u"gridLayout_6")
        self.gridLayout_6.setContentsMargins(0, 0, 0, 0)
        self.frame_11 = QFrame(self.Cam3FullFrame)
        self.frame_11.setObjectName(u"frame_11")
        self.frame_11.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_11.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_22 = QHBoxLayout(self.frame_11)
        self.horizontalLayout_22.setObjectName(u"horizontalLayout_22")
        self.Cam3_2 = QLabel(self.frame_11)
        self.Cam3_2.setObjectName(u"Cam3_2")

        self.horizontalLayout_22.addWidget(self.Cam3_2)


        self.gridLayout_6.addWidget(self.frame_11, 0, 0, 1, 1)


        self.gridLayout_5.addWidget(self.Cam3FullFrame, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Cam3FullPage)
        self.Cam4FullPage = QWidget()
        self.Cam4FullPage.setObjectName(u"Cam4FullPage")
        self.gridLayout_7 = QGridLayout(self.Cam4FullPage)
        self.gridLayout_7.setSpacing(0)
        self.gridLayout_7.setObjectName(u"gridLayout_7")
        self.gridLayout_7.setContentsMargins(0, 0, 0, 0)
        self.Cam4FullFrame = QFrame(self.Cam4FullPage)
        self.Cam4FullFrame.setObjectName(u"Cam4FullFrame")
        self.Cam4FullFrame.setFrameShape(QFrame.Shape.StyledPanel)
        self.Cam4FullFrame.setFrameShadow(QFrame.Shadow.Raised)
        self.gridLayout_8 = QGridLayout(self.Cam4FullFrame)
        self.gridLayout_8.setSpacing(0)
        self.gridLayout_8.setObjectName(u"gridLayout_8")
        self.gridLayout_8.setContentsMargins(0, 0, 0, 0)
        self.frame_13 = QFrame(self.Cam4FullFrame)
        self.frame_13.setObjectName(u"frame_13")
        self.frame_13.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_13.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_23 = QHBoxLayout(self.frame_13)
        self.horizontalLayout_23.setObjectName(u"horizontalLayout_23")
        self.Cam4_2 = QLabel(self.frame_13)
        self.Cam4_2.setObjectName(u"Cam4_2")

        self.horizontalLayout_23.addWidget(self.Cam4_2)


        self.gridLayout_8.addWidget(self.frame_13, 0, 0, 1, 1)


        self.gridLayout_7.addWidget(self.Cam4FullFrame, 0, 0, 1, 1)

        self.stackedWidget.addWidget(self.Cam4FullPage)
        self.SettingsPage = QWidget()
        self.SettingsPage.setObjectName(u"SettingsPage")
        self.verticalLayout_6 = QVBoxLayout(self.SettingsPage)
        self.verticalLayout_6.setSpacing(0)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.verticalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.frame = QFrame(self.SettingsPage)
        self.frame.setObjectName(u"frame")
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_7 = QHBoxLayout(self.frame)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.label_5 = QLabel(self.frame)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font)

        self.horizontalLayout_7.addWidget(self.label_5)

        self.comboBox = QComboBox(self.frame)
        self.comboBox.setObjectName(u"comboBox")

        self.horizontalLayout_7.addWidget(self.comboBox)

        self.label_6 = QLabel(self.frame)
        self.label_6.setObjectName(u"label_6")

        self.horizontalLayout_7.addWidget(self.label_6)

        self.comboBox_3 = QComboBox(self.frame)
        self.comboBox_3.setObjectName(u"comboBox_3")

        self.horizontalLayout_7.addWidget(self.comboBox_3)

        self.label = QLabel(self.frame)
        self.label.setObjectName(u"label")

        self.horizontalLayout_7.addWidget(self.label)

        self.comboBox_15 = QComboBox(self.frame)
        self.comboBox_15.setObjectName(u"comboBox_15")

        self.horizontalLayout_7.addWidget(self.comboBox_15)


        self.verticalLayout_6.addWidget(self.frame)

        self.frame_2 = QFrame(self.SettingsPage)
        self.frame_2.setObjectName(u"frame_2")
        self.frame_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_2.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_8 = QHBoxLayout(self.frame_2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.label_7 = QLabel(self.frame_2)
        self.label_7.setObjectName(u"label_7")

        self.horizontalLayout_8.addWidget(self.label_7)

        self.comboBox_2 = QComboBox(self.frame_2)
        self.comboBox_2.setObjectName(u"comboBox_2")

        self.horizontalLayout_8.addWidget(self.comboBox_2)

        self.label_8 = QLabel(self.frame_2)
        self.label_8.setObjectName(u"label_8")

        self.horizontalLayout_8.addWidget(self.label_8)

        self.comboBox_4 = QComboBox(self.frame_2)
        self.comboBox_4.setObjectName(u"comboBox_4")

        self.horizontalLayout_8.addWidget(self.comboBox_4)

        self.label_2 = QLabel(self.frame_2)
        self.label_2.setObjectName(u"label_2")

        self.horizontalLayout_8.addWidget(self.label_2)

        self.comboBox_16 = QComboBox(self.frame_2)
        self.comboBox_16.setObjectName(u"comboBox_16")

        self.horizontalLayout_8.addWidget(self.comboBox_16)


        self.verticalLayout_6.addWidget(self.frame_2)

        self.frame_4 = QFrame(self.SettingsPage)
        self.frame_4.setObjectName(u"frame_4")
        self.frame_4.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_4.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_9 = QHBoxLayout(self.frame_4)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.label_9 = QLabel(self.frame_4)
        self.label_9.setObjectName(u"label_9")

        self.horizontalLayout_9.addWidget(self.label_9)

        self.comboBox_5 = QComboBox(self.frame_4)
        self.comboBox_5.setObjectName(u"comboBox_5")

        self.horizontalLayout_9.addWidget(self.comboBox_5)

        self.label_10 = QLabel(self.frame_4)
        self.label_10.setObjectName(u"label_10")

        self.horizontalLayout_9.addWidget(self.label_10)

        self.comboBox_6 = QComboBox(self.frame_4)
        self.comboBox_6.setObjectName(u"comboBox_6")

        self.horizontalLayout_9.addWidget(self.comboBox_6)

        self.label_3 = QLabel(self.frame_4)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_9.addWidget(self.label_3)

        self.comboBox_17 = QComboBox(self.frame_4)
        self.comboBox_17.setObjectName(u"comboBox_17")

        self.horizontalLayout_9.addWidget(self.comboBox_17)


        self.verticalLayout_6.addWidget(self.frame_4)

        self.frame_5 = QFrame(self.SettingsPage)
        self.frame_5.setObjectName(u"frame_5")
        self.frame_5.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_5.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_10 = QHBoxLayout(self.frame_5)
        self.horizontalLayout_10.setObjectName(u"horizontalLayout_10")
        self.label_11 = QLabel(self.frame_5)
        self.label_11.setObjectName(u"label_11")

        self.horizontalLayout_10.addWidget(self.label_11)

        self.comboBox_7 = QComboBox(self.frame_5)
        self.comboBox_7.setObjectName(u"comboBox_7")

        self.horizontalLayout_10.addWidget(self.comboBox_7)

        self.label_12 = QLabel(self.frame_5)
        self.label_12.setObjectName(u"label_12")

        self.horizontalLayout_10.addWidget(self.label_12)

        self.comboBox_8 = QComboBox(self.frame_5)
        self.comboBox_8.setObjectName(u"comboBox_8")

        self.horizontalLayout_10.addWidget(self.comboBox_8)

        self.label_4 = QLabel(self.frame_5)
        self.label_4.setObjectName(u"label_4")

        self.horizontalLayout_10.addWidget(self.label_4)

        self.comboBox_18 = QComboBox(self.frame_5)
        self.comboBox_18.setObjectName(u"comboBox_18")

        self.horizontalLayout_10.addWidget(self.comboBox_18)


        self.verticalLayout_6.addWidget(self.frame_5)

        self.frame_6 = QFrame(self.SettingsPage)
        self.frame_6.setObjectName(u"frame_6")
        self.frame_6.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_6.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_11 = QHBoxLayout(self.frame_6)
        self.horizontalLayout_11.setObjectName(u"horizontalLayout_11")
        self.label_13 = QLabel(self.frame_6)
        self.label_13.setObjectName(u"label_13")

        self.horizontalLayout_11.addWidget(self.label_13)

        self.comboBox_9 = QComboBox(self.frame_6)
        self.comboBox_9.setObjectName(u"comboBox_9")

        self.horizontalLayout_11.addWidget(self.comboBox_9)

        self.label_14 = QLabel(self.frame_6)
        self.label_14.setObjectName(u"label_14")

        self.horizontalLayout_11.addWidget(self.label_14)

        self.comboBox_10 = QComboBox(self.frame_6)
        self.comboBox_10.setObjectName(u"comboBox_10")

        self.horizontalLayout_11.addWidget(self.comboBox_10)

        self.label_19 = QLabel(self.frame_6)
        self.label_19.setObjectName(u"label_19")

        self.horizontalLayout_11.addWidget(self.label_19)

        self.comboBox_19 = QComboBox(self.frame_6)
        self.comboBox_19.setObjectName(u"comboBox_19")

        self.horizontalLayout_11.addWidget(self.comboBox_19)


        self.verticalLayout_6.addWidget(self.frame_6)

        self.frame_7 = QFrame(self.SettingsPage)
        self.frame_7.setObjectName(u"frame_7")
        self.frame_7.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_7.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_12 = QHBoxLayout(self.frame_7)
        self.horizontalLayout_12.setObjectName(u"horizontalLayout_12")
        self.label_15 = QLabel(self.frame_7)
        self.label_15.setObjectName(u"label_15")

        self.horizontalLayout_12.addWidget(self.label_15)

        self.comboBox_11 = QComboBox(self.frame_7)
        self.comboBox_11.setObjectName(u"comboBox_11")

        self.horizontalLayout_12.addWidget(self.comboBox_11)

        self.label_16 = QLabel(self.frame_7)
        self.label_16.setObjectName(u"label_16")

        self.horizontalLayout_12.addWidget(self.label_16)

        self.comboBox_12 = QComboBox(self.frame_7)
        self.comboBox_12.setObjectName(u"comboBox_12")

        self.horizontalLayout_12.addWidget(self.comboBox_12)

        self.label_20 = QLabel(self.frame_7)
        self.label_20.setObjectName(u"label_20")

        self.horizontalLayout_12.addWidget(self.label_20)

        self.comboBox_20 = QComboBox(self.frame_7)
        self.comboBox_20.setObjectName(u"comboBox_20")

        self.horizontalLayout_12.addWidget(self.comboBox_20)


        self.verticalLayout_6.addWidget(self.frame_7)

        self.frame_8 = QFrame(self.SettingsPage)
        self.frame_8.setObjectName(u"frame_8")
        self.frame_8.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_8.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_13 = QHBoxLayout(self.frame_8)
        self.horizontalLayout_13.setObjectName(u"horizontalLayout_13")
        self.label_17 = QLabel(self.frame_8)
        self.label_17.setObjectName(u"label_17")

        self.horizontalLayout_13.addWidget(self.label_17)

        self.comboBox_13 = QComboBox(self.frame_8)
        self.comboBox_13.setObjectName(u"comboBox_13")

        self.horizontalLayout_13.addWidget(self.comboBox_13)

        self.label_18 = QLabel(self.frame_8)
        self.label_18.setObjectName(u"label_18")

        self.horizontalLayout_13.addWidget(self.label_18)

        self.comboBox_14 = QComboBox(self.frame_8)
        self.comboBox_14.setObjectName(u"comboBox_14")

        self.horizontalLayout_13.addWidget(self.comboBox_14)

        self.label_21 = QLabel(self.frame_8)
        self.label_21.setObjectName(u"label_21")

        self.horizontalLayout_13.addWidget(self.label_21)

        self.comboBox_21 = QComboBox(self.frame_8)
        self.comboBox_21.setObjectName(u"comboBox_21")

        self.horizontalLayout_13.addWidget(self.comboBox_21)


        self.verticalLayout_6.addWidget(self.frame_8)

        self.frame_9 = QFrame(self.SettingsPage)
        self.frame_9.setObjectName(u"frame_9")
        self.frame_9.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_9.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_14 = QHBoxLayout(self.frame_9)
        self.horizontalLayout_14.setObjectName(u"horizontalLayout_14")
        self.Save = QPushButton(self.frame_9)
        self.Save.setObjectName(u"Save")

        self.horizontalLayout_14.addWidget(self.Save)

        self.Close = QPushButton(self.frame_9)
        self.Close.setObjectName(u"Close")

        self.horizontalLayout_14.addWidget(self.Close)


        self.verticalLayout_6.addWidget(self.frame_9)

        self.stackedWidget.addWidget(self.SettingsPage)

        self.verticalLayout_2.addWidget(self.stackedWidget)


        self.horizontalLayout_4.addWidget(self.camsframe)


        self.verticalLayout.addWidget(self.MainFrame)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stackedWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.Cam1.setText(QCoreApplication.translate("MainWindow", u"Cam1", None))
        self.Cam2.setText(QCoreApplication.translate("MainWindow", u"Cam2", None))
        self.Cam4.setText(QCoreApplication.translate("MainWindow", u"Cam3", None))
        self.Cam3.setText(QCoreApplication.translate("MainWindow", u"Cam4", None))
        self.Title.setText(QCoreApplication.translate("MainWindow", u"Atalantis UI", None))
        self.label_22.setText("")
        self.label_23.setText("")
        self.StutusLabel.setText("")
        self.ShutDownButton.setText(QCoreApplication.translate("MainWindow", u"ShutDown", None))
        self.Home_btn.setText(QCoreApplication.translate("MainWindow", u"Home", None))
        self.SettingsButton.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.CamsButton.setText(QCoreApplication.translate("MainWindow", u"Cams", None))
        self.Arm_btn.setText(QCoreApplication.translate("MainWindow", u"Arm", None))
        self.Dis_Arm_btn.setText(QCoreApplication.translate("MainWindow", u"DisArm", None))
        self.Standby.setText(QCoreApplication.translate("MainWindow", u"StandBy", None))
        self.pilot_btn.setText(QCoreApplication.translate("MainWindow", u"Pilot", None))
        self.c_pilot_btn.setText(QCoreApplication.translate("MainWindow", u"C.Pilot", None))
        self.pushButton.setText(QCoreApplication.translate("MainWindow", u"OAK Cam", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"Live Telementry", None))
        self.depth.setText(QCoreApplication.translate("MainWindow", u"Depth:", None))
        self.volt.setText(QCoreApplication.translate("MainWindow", u"Voltage:", None))
        self.current.setText(QCoreApplication.translate("MainWindow", u"current:", None))
        self.mode.setText(QCoreApplication.translate("MainWindow", u"Mode:", None))
        self.temp.setText(QCoreApplication.translate("MainWindow", u"temp:", None))
        self.Cam1Label.setText(QCoreApplication.translate("MainWindow", u"Cam1", None))
        self.Cam3Label.setText(QCoreApplication.translate("MainWindow", u"Cam3", None))
        self.Cam4Label.setText(QCoreApplication.translate("MainWindow", u"Cam4", None))
        self.Cam1FullLabel.setText(QCoreApplication.translate("MainWindow", u"Cam1", None))
        self.Cam2FullLabel.setText(QCoreApplication.translate("MainWindow", u"Cam2", None))
        self.Cam3_2.setText(QCoreApplication.translate("MainWindow", u"Cam3", None))
        self.Cam4_2.setText(QCoreApplication.translate("MainWindow", u"Cam4", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Front", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"OAK CAM", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Right", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Left", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Cam1", None))
        self.label_9.setText(QCoreApplication.translate("MainWindow", u"Up", None))
        self.label_10.setText(QCoreApplication.translate("MainWindow", u"Down", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Cam2", None))
        self.label_11.setText(QCoreApplication.translate("MainWindow", u"Gripper1 ON", None))
        self.label_12.setText(QCoreApplication.translate("MainWindow", u"Gripper1 OFF", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Cam3", None))
        self.label_13.setText(QCoreApplication.translate("MainWindow", u"Gripper2 ON", None))
        self.label_14.setText(QCoreApplication.translate("MainWindow", u"Gripper2 OFF", None))
        self.label_19.setText(QCoreApplication.translate("MainWindow", u"Bilge Tool", None))
        self.label_15.setText(QCoreApplication.translate("MainWindow", u"Manual", None))
        self.label_16.setText(QCoreApplication.translate("MainWindow", u"Stabalize", None))
        self.label_20.setText(QCoreApplication.translate("MainWindow", u"Arm", None))
        self.label_17.setText(QCoreApplication.translate("MainWindow", u"DeapthHold", None))
        self.label_18.setText(QCoreApplication.translate("MainWindow", u"Restart", None))
        self.label_21.setText(QCoreApplication.translate("MainWindow", u"Dis Arm", None))
        self.Save.setText(QCoreApplication.translate("MainWindow", u"Save", None))
        self.Close.setText(QCoreApplication.translate("MainWindow", u"Close", None))
    # retranslateUi

