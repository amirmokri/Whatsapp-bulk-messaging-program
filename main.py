import csv
import os
import sys
import re
import sqlite3
import xlrd
import requests
import time
import json
from PyQt5.QtGui import QBrush, QTextCursor, QColor, QRegExpValidator, QIcon, QPixmap, QFontDatabase, QFont
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer, QPoint, QRegExp, QAbstractTableModel
from PyQt5.QtSql import QSqlDatabase, QSqlQueryModel, QSqlQuery
from pytz import timezone
from jdatetime import datetime as dt
from PyQt5.QtWidgets import QApplication, QMainWindow, QFileDialog, QMessageBox, QDialog, QDesktopWidget
from wasender import Ui_MainWindow
import icons_rc
from browserCtrl import Web
from src import dpi
from appLog import log


class Main():

    def __init__(self):
        super(Main, self).__init__()
        app = QApplication(sys.argv)
        self.__LICENS__ = True
        self.__VERSION__ = '1.0'
        self.cv = 0
        self.Net = None
        self.User = True
        log.info(fr"===== Program Runing {self.__VERSION__} =====")
        self.insert = NetWork(version=self.__VERSION__)
        self.insert.start()
        # self.insert.Checker.connect(self.qthreadInsert)
        self.userChck()

        self.MainWindow = myQMainWindow()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self.MainWindow)
        self.MainWindow.center()
        
        # Set minimum window size for better responsiveness
        self.MainWindow.setMinimumSize(900, 650)
        font_db2 = QFontDatabase()
        font_id2 = font_db2.addApplicationFont(r"fonts\MesloLGS NF.ttf")
        font_db2.applicationFontFamilies(font_id2)
        with open("./src/lang/translations.json", encoding="utf8") as f:
            self.lang = json.load(f)
        self.ln = self.lang["translatables"]
        self.languageConf()
        self.cln = self.ui.langs.currentText()   # current language
        if not os.path.exists('temp'):
            os.mkdir('temp')
        self.dbPath = r"./temp/temporary.data"
        self.reviewedCount = 0
        self.MainWindow.setWindowFlags(self.MainWindow.windowFlags() | Qt.FramelessWindowHint)
        self.MainWindow.setAttribute(Qt.WA_TranslucentBackground)
        self.ui.btn_close.clicked.connect(self.MainWindow.close)
        self.ui.btn_maxmin.clicked.connect(self.maxmin)
        self.ui.btn_min.clicked.connect(self.MainWindow.showMinimized)
        self.ui.btn_export.clicked.connect(self.export)
        self.ui.btn_gnarate.clicked.connect(self.generate)
        self.ui.btn_clear.clicked.connect(self.clearList)
        self.ui.btn_img.clicked.connect(self.selectIMG)
        self.ui.lb_version.setText(self.__VERSION__)
        regex = QRegExp("^(?!0+$)[0-9]+$")
        self.validator = QRegExpValidator(regex)
        # forms init
        self.initGenerate()
        self.initImport()
        self.initAccountList()

        icon = QIcon()
        icon.addPixmap(QPixmap(":/main/icon.ico"), QIcon.Normal, QIcon.Off)
        self.MainWindow.setWindowIcon(icon)
        self.oldPos = self.MainWindow.pos()
        self.areaCode = self.ui.areaCode.text()
        self.RememberLogin = True
        self.ui.sleepMin.setValidator(self.validator)
        self.ui.sleepMin.setMaxLength(4)
        self.ui.sleepMax.setValidator(self.validator)
        self.ui.sleepMax.setMaxLength(4)
        self.p = ''  # Image path for single image sending
        self.v = ''  # Video path for combined media sending
        self.combined_img_path = ''  # Image path for combined media sending
        
        # Create and add the Combined Media tab programmatically
        self.initCombinedTab()
        
        # Apply modern UI styling
        self.applyModernStyling()
        
        self.ui.btn_import.clicked.connect(self.importer)
        self.ui.btn_acclist.clicked.connect(self.accountsList)
        self.ui.btn_start.clicked.connect(self.StarT)
        self.ui.btn_stop.clicked.connect(self.stop_progress)
        self.ui.LogBox.setReadOnly(True)
        self.ui.LogBox.setTextInteractionFlags(Qt.NoTextInteraction)  # non-selectable Text in QPlainTextEdit
        self.ui.langs.currentIndexChanged.connect(self.languageSet)
        self.languageSet()

        self.MainWindow.show()
        sys.exit(app.exec_())

    def initCombinedTab(self):
        """
        Initialize and add the Combined Media tab to the UI programmatically.
        This tab allows sending text, image, and video together with humanized delays.
        """
        from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QTextEdit, QPushButton, QFrame, QLineEdit, QGridLayout, QScrollArea, QSizePolicy
        from PyQt5.QtCore import Qt
        
        # Create the Combined Media tab widget
        self.ui.tab_combined = QWidget()
        self.ui.tab_combined.setObjectName("tab_combined")
        
        # Main layout for combined tab with better spacing
        mainLayout = QVBoxLayout(self.ui.tab_combined)
        mainLayout.setSpacing(20)
        mainLayout.setContentsMargins(20, 20, 20, 20)
        
        # Note label at the top - Important info box
        noteFrame = QFrame()
        noteFrame.setStyleSheet("""
            QFrame {
                background-color: #FFF3CD;
                border: 2px solid #FFC107;
                border-radius: 10px;
                padding: 15px;
            }
        """)
        noteLayout = QVBoxLayout(noteFrame)
        self.ui.combined_note = QLabel()
        self.ui.combined_note.setWordWrap(True)
        self.ui.combined_note.setStyleSheet("""
            color: #856404;
            font-size: 10pt;
            font-weight: 600;
            background: transparent;
            border: none;
        """)
        noteLayout.addWidget(self.ui.combined_note)
        mainLayout.addWidget(noteFrame)
        
        # Text message section with card design
        textCard = QFrame()
        textCard.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #E0E0E0;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        textCardLayout = QVBoxLayout(textCard)
        textCardLayout.setSpacing(10)
        
        self.ui.label_combined_text = QLabel()
        self.ui.label_combined_text.setStyleSheet("""
            color: #2A2F32;
            font-size: 11pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        textCardLayout.addWidget(self.ui.label_combined_text)
        
        self.ui.combinedTextMSG = QTextEdit()
        self.ui.combinedTextMSG.setMinimumHeight(100)
        self.ui.combinedTextMSG.setMaximumHeight(150)
        self.ui.combinedTextMSG.setPlaceholderText("Enter your message here...")
        self.ui.combinedTextMSG.setStyleSheet("""
            QTextEdit {
                background-color: #F8F9FA;
                border: 2px solid #DADADA;
                border-radius: 8px;
                padding: 10px;
                font-size: 10pt;
                color: #2A2F32;
            }
            QTextEdit:focus {
                border: 2px solid #128C7E;
                background-color: white;
            }
        """)
        textCardLayout.addWidget(self.ui.combinedTextMSG)
        mainLayout.addWidget(textCard)
        
        # Image section with card design
        imageCard = QFrame()
        imageCard.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #E0E0E0;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        imageCardLayout = QVBoxLayout(imageCard)
        imageCardLayout.setSpacing(10)
        
        self.ui.label_combined_image = QLabel()
        self.ui.label_combined_image.setStyleSheet("""
            color: #2A2F32;
            font-size: 11pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        imageCardLayout.addWidget(self.ui.label_combined_image)
        
        imageContentLayout = QHBoxLayout()
        imageContentLayout.setSpacing(15)
        
        self.ui.btn_combined_img = QPushButton("📷 Choose Image")
        self.ui.btn_combined_img.setMinimumHeight(45)
        self.ui.btn_combined_img.setMaximumWidth(180)
        self.ui.btn_combined_img.clicked.connect(self.selectCombinedIMG)
        self.ui.btn_combined_img.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #128C7E, stop:1 #075E54);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: 600;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #25D366, stop:1 #20BA5A);
            }
        """)
        imageContentLayout.addWidget(self.ui.btn_combined_img)
        
        imageInfoLayout = QVBoxLayout()
        self.ui.combinedImgName = QLabel("No image selected")
        self.ui.combinedImgName.setStyleSheet("""
            color: #6C757D;
            font-size: 10pt;
            background: transparent;
            border: none;
        """)
        imageInfoLayout.addWidget(self.ui.combinedImgName)
        imageContentLayout.addLayout(imageInfoLayout)
        
        self.ui.combinedImgShow = QLabel()
        self.ui.combinedImgShow.setFixedSize(100, 100)
        self.ui.combinedImgShow.setScaledContents(True)
        self.ui.combinedImgShow.setStyleSheet("""
            QLabel {
                background-color: #F8F9FA;
                border: 2px dashed #DADADA;
                border-radius: 8px;
            }
        """)
        imageContentLayout.addWidget(self.ui.combinedImgShow)
        
        imageContentLayout.addStretch()
        imageCardLayout.addLayout(imageContentLayout)
        mainLayout.addWidget(imageCard)
        
        # Video section with card design
        videoCard = QFrame()
        videoCard.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 2px solid #E0E0E0;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        videoCardLayout = QVBoxLayout(videoCard)
        videoCardLayout.setSpacing(10)
        
        self.ui.label_combined_video = QLabel()
        self.ui.label_combined_video.setStyleSheet("""
            color: #2A2F32;
            font-size: 11pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        videoCardLayout.addWidget(self.ui.label_combined_video)
        
        videoContentLayout = QHBoxLayout()
        videoContentLayout.setSpacing(15)
        
        self.ui.btn_video = QPushButton("🎥 Choose Video")
        self.ui.btn_video.setMinimumHeight(45)
        self.ui.btn_video.setMaximumWidth(180)
        self.ui.btn_video.clicked.connect(self.selectVideo)
        self.ui.btn_video.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #128C7E, stop:1 #075E54);
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 11pt;
                font-weight: 600;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #25D366, stop:1 #20BA5A);
            }
        """)
        videoContentLayout.addWidget(self.ui.btn_video)
        
        videoInfoLayout = QVBoxLayout()
        self.ui.videoName = QLabel("No video selected")
        self.ui.videoName.setStyleSheet("""
            color: #6C757D;
            font-size: 10pt;
            background: transparent;
            border: none;
        """)
        videoInfoLayout.addWidget(self.ui.videoName)
        videoContentLayout.addLayout(videoInfoLayout)
        
        videoContentLayout.addStretch()
        videoCardLayout.addLayout(videoContentLayout)
        mainLayout.addWidget(videoCard)
        
        # Delay settings frame with better design
        delayFrame = QFrame()
        delayFrame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                          stop:0 #E3F2FD, stop:1 #BBDEFB);
                border: 2px solid #2196F3;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        delayLayout = QVBoxLayout(delayFrame)
        delayLayout.setSpacing(15)
        
        self.ui.label_humanize_delay = QLabel()
        self.ui.label_humanize_delay.setStyleSheet("""
            color: #1565C0;
            font-size: 11pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        delayLayout.addWidget(self.ui.label_humanize_delay)
        
        delayInputLayout = QHBoxLayout()
        delayInputLayout.setSpacing(10)
        
        self.ui.mediaDelay = QLineEdit()
        self.ui.mediaDelay.setValidator(self.validator)
        self.ui.mediaDelay.setMaxLength(3)
        self.ui.mediaDelay.setPlaceholderText("3")
        self.ui.mediaDelay.setFixedSize(70, 40)
        self.ui.mediaDelay.setAlignment(Qt.AlignCenter)
        self.ui.mediaDelay.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #2196F3;
                border-radius: 8px;
                font-size: 14pt;
                font-weight: bold;
                color: #1565C0;
            }
            QLineEdit:focus {
                border: 2px solid #0D47A1;
            }
        """)
        delayInputLayout.addWidget(self.ui.mediaDelay)
        
        delayLabelText = QLabel("seconds between each media")
        delayLabelText.setStyleSheet("""
            color: #1565C0;
            font-size: 10pt;
            background: transparent;
            border: none;
        """)
        delayInputLayout.addWidget(delayLabelText)
        delayInputLayout.addStretch()
        
        delayLayout.addLayout(delayInputLayout)
        mainLayout.addWidget(delayFrame)
        
        # Sleep interval settings (between contacts) with better design
        sleepFrame = QFrame()
        sleepFrame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                          stop:0 #F3E5F5, stop:1 #E1BEE7);
                border: 2px solid #9C27B0;
                border-radius: 12px;
                padding: 15px;
            }
        """)
        sleepLayout = QVBoxLayout(sleepFrame)
        sleepLayout.setSpacing(15)
        
        sleepLabel = QLabel("Delay Between Contacts:")
        sleepLabel.setStyleSheet("""
            color: #6A1B9A;
            font-size: 11pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        sleepLayout.addWidget(sleepLabel)
        
        sleepInputLayout = QHBoxLayout()
        sleepInputLayout.setSpacing(10)
        
        self.ui.sleepMin_C = QLineEdit()
        self.ui.sleepMin_C.setValidator(self.validator)
        self.ui.sleepMin_C.setMaxLength(4)
        self.ui.sleepMin_C.setPlaceholderText("3")
        self.ui.sleepMin_C.setFixedSize(70, 40)
        self.ui.sleepMin_C.setAlignment(Qt.AlignCenter)
        self.ui.sleepMin_C.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #9C27B0;
                border-radius: 8px;
                font-size: 14pt;
                font-weight: bold;
                color: #6A1B9A;
            }
            QLineEdit:focus {
                border: 2px solid #4A148C;
            }
        """)
        sleepInputLayout.addWidget(self.ui.sleepMin_C)
        
        toLabel = QLabel("to")
        toLabel.setStyleSheet("""
            color: #6A1B9A;
            font-size: 10pt;
            font-weight: bold;
            background: transparent;
            border: none;
        """)
        sleepInputLayout.addWidget(toLabel)
        
        self.ui.sleepMax_C = QLineEdit()
        self.ui.sleepMax_C.setValidator(self.validator)
        self.ui.sleepMax_C.setMaxLength(4)
        self.ui.sleepMax_C.setPlaceholderText("6")
        self.ui.sleepMax_C.setFixedSize(70, 40)
        self.ui.sleepMax_C.setAlignment(Qt.AlignCenter)
        self.ui.sleepMax_C.setStyleSheet("""
            QLineEdit {
                background-color: white;
                border: 2px solid #9C27B0;
                border-radius: 8px;
                font-size: 14pt;
                font-weight: bold;
                color: #6A1B9A;
            }
            QLineEdit:focus {
                border: 2px solid #4A148C;
            }
        """)
        sleepInputLayout.addWidget(self.ui.sleepMax_C)
        
        secondsLabel = QLabel("seconds")
        secondsLabel.setStyleSheet("""
            color: #6A1B9A;
            font-size: 10pt;
            background: transparent;
            border: none;
        """)
        sleepInputLayout.addWidget(secondsLabel)
        sleepInputLayout.addStretch()
        
        sleepLayout.addLayout(sleepInputLayout)
        mainLayout.addWidget(sleepFrame)
        
        mainLayout.addStretch()
        
        # Add the combined tab to the tab widget
        self.ui.start_tab.addTab(self.ui.tab_combined, "Combined Media")
        
        log.debug("Combined Media tab initialized")

    def applyModernStyling(self):
        """
        Apply world-class, professional styling to the entire application.
        Uses a cohesive color scheme inspired by modern design principles.
        """
        # Premium color palette inspired by modern apps
        # Primary: WhatsApp Green (#25D366)
        # Secondary: Dark charcoal (#2A2F32)
        # Accent: Bright blue (#0088CC)
        # Background: Clean white/light gray
        # Success: Green, Warning: Orange, Error: Red
        
        # Ultra-modern button style with depth and shadow
        modern_button_style = """
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #128C7E, stop:0.5 #075E54, stop:1 #128C7E);
                color: white;
                border: none;
                border-radius: 10px;
                padding: 12px 25px;
                font-size: 11pt;
                font-weight: 600;
                min-height: 40px;
                margin: 4px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #25D366, stop:0.5 #20BA5A, stop:1 #25D366);
                box-shadow: 0 4px 12px rgba(37, 211, 102, 0.4);
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                          stop:0 #075E54, stop:0.5 #054940, stop:1 #075E54);
                padding-top: 14px;
                padding-bottom: 10px;
            }
            QPushButton:disabled {
                background: #CCCCCC;
                color: #888888;
            }
        """
        
        # Apply to main action buttons
        try:
            self.ui.btn_import.setStyleSheet(modern_button_style)
            self.ui.btn_gnarate.setStyleSheet(modern_button_style)
            self.ui.btn_export.setStyleSheet(modern_button_style)
            self.ui.btn_clear.setStyleSheet(modern_button_style)
            self.ui.btn_acclist.setStyleSheet(modern_button_style)
            self.ui.btn_img.setStyleSheet(modern_button_style)
        except:
            log.exception("Error applying button styles")
        
        # Spectacular START button - the hero element
        try:
            self.ui.btn_start.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #25D366, stop:0.5 #20BA5A, stop:1 #1DA851);
                    color: white;
                    border: none;
                    border-radius: 20px;
                    font-size: 28pt;
                    font-weight: bold;
                    padding: 15px;
                    text-transform: uppercase;
                    letter-spacing: 2px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #34E877, stop:0.5 #2DD06A, stop:1 #25D366);
                    box-shadow: 0 8px 24px rgba(37, 211, 102, 0.6);
                    transform: scale(1.02);
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #1DA851, stop:0.5 #1A9349, stop:1 #178741);
                    padding-top: 18px;
                    padding-bottom: 12px;
                }
                QPushButton:disabled {
                    background: #DDDDDD;
                    color: #999999;
                }
            """)
        except:
            log.exception("Error applying start button style")
        
        # Critical STOP button - danger zone
        try:
            self.ui.btn_stop.setStyleSheet("""
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #FF9500, stop:0.5 #FF8000, stop:1 #FF6B00);
                    color: white;
                    border: none;
                    border-radius: 15px;
                    font-size: 12pt;
                    font-weight: bold;
                    padding: 10px 25px;
                    min-height: 40px;
                }
                QPushButton:hover {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #FF3B30, stop:0.5 #FF2D20, stop:1 #FF1F10);
                    box-shadow: 0 6px 20px rgba(255, 59, 48, 0.5);
                }
                QPushButton:pressed {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #CC0000, stop:0.5 #BB0000, stop:1 #AA0000);
                }
                QPushButton:disabled {
                    background: #DDDDDD;
                    color: #999999;
                }
            """)
        except:
            log.exception("Error applying stop button style")
        
        # Main container with professional background
        try:
            self.ui.Main.setStyleSheet("""
                QWidget#Main {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #ECE5DD, stop:1 #D9D9D9);
                    border-radius: 15px;
                    padding: 8px;
                }
                QTableView {
                    background-color: white;
                    border: 2px solid #DADADA;
                    border-radius: 8px;
                    selection-background-color: #25D366;
                    selection-color: white;
                    font-size: 10pt;
                    padding: 5px;
                }
                QTableView::item {
                    padding: 8px;
                    margin: 2px;
                }
                QTableView::item:selected {
                    background-color: #25D366;
                    color: white;
                }
                QHeaderView::section {
                    background-color: #075E54;
                    color: white;
                    padding: 12px 8px;
                    border: none;
                    font-weight: bold;
                    font-size: 10pt;
                }
            """)
        except:
            pass
        
        # Number list frame - clean and modern
        try:
            self.ui.frame_msg.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #F8F9FA, stop:1 #E9ECEF);
                    border: 2px solid #DADADA;
                    border-radius: 12px;
                    padding: 5px;
                    margin: 3px;
                }
                QLabel {
                    color: #2A2F32;
                    font-weight: 600;
                }
            """)
            
            self.ui.frame_numLebel.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #128C7E, stop:1 #075E54);
                    border-radius: 10px;
                    border: none;
                    padding: 8px;
                    margin: 5px;
                }
                QLabel {
                    color: white;
                    font-size: 14pt;
                    font-weight: bold;
                    padding: 5px;
                }
            """)
        except:
            pass
        
        # Control panel with tabs
        try:
            self.ui.frame_btn.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #F8F9FA, stop:1 #E9ECEF);
                    border: 2px solid #DADADA;
                    border-radius: 12px;
                    padding: 8px;
                    margin: 3px;
                }
            """)
            
            # Tab widget styling - Gorgeous tabs
            self.ui.start_tab.setStyleSheet("""
                QTabWidget::pane {
                    border: 2px solid #DADADA;
                    border-radius: 10px;
                    background: white;
                    padding: 15px;
                    margin-top: 5px;
                }
                QTabBar::tab {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #F8F9FA, stop:1 #E9ECEF);
                    border: 2px solid #DADADA;
                    border-bottom: none;
                    border-top-left-radius: 10px;
                    border-top-right-radius: 10px;
                    padding: 12px 25px;
                    margin-right: 4px;
                    margin-top: 3px;
                    color: #495057;
                    font-weight: 700;
                    font-size: 10pt;
                    min-width: 90px;
                }
                QTabBar::tab:selected {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #128C7E, stop:1 #075E54);
                    color: white;
                    border-color: #128C7E;
                    padding: 14px 25px;
                    margin-top: 0px;
                }
                QTabBar::tab:hover:!selected {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #25D366, stop:1 #20BA5A);
                    color: white;
                }
                QWidget {
                    background-color: white;
                }
            """)
        except:
            pass
        
        # Bottom control panel
        try:
            self.ui.frame_botton_controller.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                                              stop:0 #F8F9FA, stop:1 #E9ECEF);
                    border: 2px solid #DADADA;
                    border-radius: 12px;
                    padding: 10px;
                    margin: 3px;
                }
                QPlainTextEdit {
                    background-color: #2A2F32;
                    color: #25D366;
                    border: 2px solid #128C7E;
                    border-radius: 8px;
                    padding: 10px;
                    margin: 3px;
                    font-family: 'Consolas', 'Courier New', monospace;
                    font-size: 9pt;
                    selection-background-color: #075E54;
                    line-height: 1.4;
                }
            """)
        except:
            pass
        
        # LCD displays with premium look
        try:
            self.ui.frame_LCD.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #2C3E50, stop:1 #34495E);
                    border: 3px solid #128C7E;
                    border-radius: 12px;
                    padding: 10px;
                    margin: 5px;
                }
                QLCDNumber {
                    background: transparent;
                    color: #25D366;
                    border: none;
                    margin: 3px;
                }
            """)
            
            self.ui.frame_LCD_label.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                              stop:0 #2C3E50, stop:1 #34495E);
                    border: 3px solid #128C7E;
                    border-radius: 12px;
                    padding: 10px;
                    margin: 5px;
                }
                QLabel {
                    color: white;
                    font-weight: bold;
                    font-size: 10pt;
                    background: transparent;
                    padding: 5px;
                }
            """)
        except:
            pass
        
        # Text inputs and text areas - Enhanced
        try:
            text_input_style = """
                QTextEdit, QLineEdit {
                    background-color: white;
                    color: #2A2F32;
                    border: 2px solid #DADADA;
                    border-radius: 10px;
                    padding: 12px;
                    font-size: 10pt;
                    selection-background-color: #25D366;
                    selection-color: white;
                }
                QTextEdit:focus, QLineEdit:focus {
                    border: 2px solid #128C7E;
                    background-color: #F8FFFC;
                }
                QTextEdit:hover, QLineEdit:hover {
                    border: 2px solid #A0A0A0;
                }
            """
            # Apply to various text inputs
            self.ui.textMSG.setStyleSheet(text_input_style)
            self.ui.caption.setStyleSheet(text_input_style)
            if hasattr(self.ui, 'combinedTextMSG'):
                self.ui.combinedTextMSG.setStyleSheet(text_input_style)
            
            # Style delay inputs with better visibility
            delay_input_style = """
                QLineEdit {
                    background-color: white;
                    color: #2A2F32;
                    border: 2px solid #DADADA;
                    border-radius: 8px;
                    padding: 10px;
                    font-size: 12pt;
                    font-weight: bold;
                    selection-background-color: #25D366;
                }
                QLineEdit:focus {
                    border: 3px solid #128C7E;
                }
            """
            self.ui.sleepMin.setStyleSheet(delay_input_style)
            self.ui.sleepMax.setStyleSheet(delay_input_style)
            self.ui.sleepMin_I.setStyleSheet(delay_input_style)
            self.ui.sleepMax_I.setStyleSheet(delay_input_style)
            
            # Style the sleep/delay frames with better spacing
            self.ui.frame_sleep.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #F3E5F5, stop:1 #E1BEE7);
                    border: 2px solid #9C27B0;
                    border-radius: 12px;
                    padding: 15px;
                    margin: 8px;
                }
                QLabel {
                    color: #6A1B9A;
                    font-weight: bold;
                    font-size: 10pt;
                    background: transparent;
                    border: none;
                }
                QLineEdit {
                    background-color: white;
                    border: 2px solid #9C27B0;
                    border-radius: 8px;
                    padding: 10px;
                    color: #6A1B9A;
                    font-weight: bold;
                    font-size: 12pt;
                }
            """)
            
            self.ui.frame.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #F3E5F5, stop:1 #E1BEE7);
                    border: 2px solid #9C27B0;
                    border-radius: 12px;
                    padding: 15px;
                    margin: 8px;
                }
                QLabel {
                    color: #6A1B9A;
                    font-weight: bold;
                    font-size: 10pt;
                    background: transparent;
                    border: none;
                }
                QLineEdit {
                    background-color: white;
                    border: 2px solid #9C27B0;
                    border-radius: 8px;
                    padding: 10px;
                    color: #6A1B9A;
                    font-weight: bold;
                    font-size: 12pt;
                }
            """)
            
        except:
            pass
        
        # Top bar (title bar) styling
        try:
            self.ui.frame_TabBar.setStyleSheet("""
                QFrame {
                    background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                                              stop:0 #128C7E, stop:1 #075E54);
                    border-radius: 15px;
                }
                QLabel {
                    color: white;
                    font-weight: bold;
                }
                QLineEdit, QComboBox {
                    background-color: rgba(255, 255, 255, 0.9);
                    color: #2A2F32;
                    border: 2px solid rgba(255, 255, 255, 0.5);
                    border-radius: 6px;
                    padding: 4px 8px;
                    font-weight: 600;
                }
                QLineEdit:focus, QComboBox:focus {
                    border: 2px solid white;
                    background-color: white;
                }
                QComboBox::drop-down {
                    border: none;
                }
                QComboBox::down-arrow {
                    image: url(down_arrow.png);
                    width: 12px;
                    height: 12px;
                }
            """)
            
            # Window control buttons (min, max, close)
            self.ui.btn_close.setStyleSheet("""
                QPushButton {
                    background-color: #FF3B30;
                    color: white;
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #FF1F10;
                }
            """)
            
            self.ui.btn_min.setStyleSheet("""
                QPushButton {
                    background-color: #FFD60A;
                    color: #2A2F32;
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #FFC700;
                }
            """)
            
            self.ui.btn_maxmin.setStyleSheet("""
                QPushButton {
                    background-color: #32D74B;
                    color: white;
                    border-radius: 5px;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: #28C940;
                }
            """)
        except:
            pass
        
        log.debug("World-class modern styling applied successfully")

    def languageConf(self):
        self.ui.langs.clear()
        for i, l in enumerate(self.lang["languages"]):
            self.ui.langs.addItem("")
            self.ui.langs.setItemText(i, l)
            if i == 0:
                self.ui.langs.setCurrentIndex(i)

    def languageSet(self):
        self.cln = self.ui.langs.currentText()
        log.debug(fr"change language to `{self.cln}`")
        try:
            self.ui.btn_import.setText(self.ln["btn_import"][self.cln])
            self.ui.btn_import.setToolTip(self.ln["btn_import_ttp"][self.cln])
            self.ui.btn_gnarate.setText(self.ln["btn_gnarate"][self.cln])
            self.ui.btn_gnarate.setToolTip(self.ln["btn_gnarate_ttp"][self.cln])
            self.ui.btn_export.setText(self.ln["btn_export"][self.cln])
            self.ui.btn_export.setToolTip(self.ln["btn_export_ttp"][self.cln])
            self.ui.btn_clear.setText(self.ln["btn_clear"][self.cln])
            self.ui.btn_clear.setToolTip(self.ln["btn_clear_ttp"][self.cln])
            self.ui.btn_acclist.setText(self.ln["btn_acclist"][self.cln])
            self.ui.btn_acclist.setToolTip(self.ln["btn_acclist_ttp"][self.cln])
            self.ui.btn_start.setText(self.ln["btn_start"][self.cln])
            self.ui.btn_start.setToolTip(self.ln["btn_start_ttp"][self.cln])
            self.ui.btn_stop.setText(self.ln["btn_stop"][self.cln])
            self.ui.btn_stop.setToolTip(self.ln["btn_stop_ttp"][self.cln])
            self.ui.whatsAppNumbers.setText(self.ln["whatsAppNumbers"][self.cln])
            self.ui.label_count_txt.setText(self.ln["label_count_txt"][self.cln])
            self.ui.label_count_txt_3.setText(self.ln["label_count_txt_3"][self.cln])
            self.ui.label_count_txt_4.setText(self.ln["label_count_txt_4"][self.cln])
            self.ui.label_count_txt_5.setText(self.ln["label_count_txt_5"][self.cln])
            self.ui.textBrowser.setText(self.ln["textBrowser"][self.cln])
            self.ui.start_tab.setTabText(self.ui.start_tab.indexOf(
                self.ui.tab_Analyz), self.ln["start_tab_a"][self.cln])
            self.ui.start_tab.setTabText(self.ui.start_tab.indexOf(self.ui.tab_msg), self.ln["start_tab_m"][self.cln])
            self.ui.start_tab.setTabText(self.ui.start_tab.indexOf(self.ui.tab_img), self.ln["start_tab_i"][self.cln])
            self.ui.frame_LCD_label.setToolTip(self.ln["frame_LCD_label"][self.cln])
            self.ui.frame_LCD.setToolTip(self.ln["frame_LCD"][self.cln])
            self.ui.LogBox.setToolTip(self.ln["LogBox"][self.cln])
            self.ui.frame_msg.setToolTip(self.ln["frame_msg"][self.cln])
            self.ui.tab_Analyz.setToolTip(self.ln["tab_Analyz_ttp"][self.cln])
            self.ui.btn_close.setToolTip(self.ln["btn_close"][self.cln])
            self.ui.btn_min.setToolTip(self.ln["btn_min"][self.cln])
            self.ui.btn_maxmin.setToolTip(self.ln["btn_maxmin"][self.cln])
            self.ui.label.setText(self.ln["label"][self.cln])
            self.ui.textMSG.setToolTip(self.ln["textMSG"][self.cln])
            self.ui.label_2.setText(self.ln["label_2"][self.cln])
            self.ui.label_3.setText(self.ln["label_3"][self.cln])
            self.ui.sleepMax.setToolTip(self.ln["sleepMax"][self.cln])
            self.ui.sleepMin.setToolTip(self.ln["sleepMin"][self.cln])
            self.ui.label_11.setText(self.ln["label_11"][self.cln])
            self.ui.label_10.setText(self.ln["label_10"][self.cln])
            self.ui.sleepMax_I.setToolTip(self.ln["sleepMax"][self.cln])
            self.ui.sleepMin_I.setToolTip(self.ln["sleepMin"][self.cln])
        except:
            log.exception("")
        try:
            self.ui.start_tab.setTabText(self.ui.start_tab.indexOf(self.ui.tab_combined), self.ln["start_tab_c"][self.cln])
            self.ui.tab_combined.setToolTip(self.ln["tab_combined"][self.cln])
            self.ui.btn_video.setText(self.ln["btn_video"][self.cln])
            self.ui.btn_video.setToolTip(self.ln["btn_video_ttp"][self.cln])
            self.ui.label_combined_text.setText(self.ln["label_combined_text"][self.cln])
            self.ui.label_combined_image.setText(self.ln["label_combined_image"][self.cln])
            self.ui.label_combined_video.setText(self.ln["label_combined_video"][self.cln])
            self.ui.combined_note.setText(self.ln["combined_note"][self.cln])
            self.ui.label_humanize_delay.setText(self.ln["label_humanize_delay"][self.cln])
        except:
            log.exception("Error setting combined media translations")
        try:
            self.ui.label_caption.setText(self.ln["label_caption"][self.cln])
            self.ui.caption.setToolTip(self.ln["caption_ttp"][self.cln])
            self.ui.btn_img.setText(self.ln["btn_img"][self.cln])
            self.ui.btn_img.setToolTip(self.ln["btn_img_ttp"][self.cln])
            self.ui.tab_msg.setToolTip(self.ln["tab_msg"][self.cln])
            self.ui.tab_img.setToolTip(self.ln["tab_img"][self.cln])
            self.ui.areaCode.setToolTip(self.ln["areaCode"][self.cln])
            self.ui.areaCode.setPlaceholderText(self.ln["areacode_hldr"][self.cln])
            self.ui.langs.setToolTip(self.ln["langs"][self.cln])
        except:
            log.exception("")
        try:
            self.fia.btn_importaccount.setText(self.ln["fia_btn_importaccount"][self.cln])
            self.fia.btn_importaccount.setToolTip(self.ln["fia_btn_importaccount_ttp"][self.cln])
            self.fia.btn_addnewtel.setPlaceholderText(self.ln["fia_btn_addnewtel_phdr"][self.cln])
            self.fia.label_2.setText(self.ln["fia_label_2"][self.cln])
            self.fia.btn_import_cancel.setText(self.ln["btn_cancel"][self.cln])
            self.fia.btn_import_cancel.setToolTip(self.ln["fia_btn_import_cancel_ttp"][self.cln])
        except:
            log.exception("")
        try:
            self.fi.label.setText(self.ln["fi_label"][self.cln])
            self.fi.btn_importFile.setText(self.ln["fi_btn_importFile"][self.cln])
            self.fi.btn_importFile.setToolTip(self.ln["fi_btn_importFile_ttp"][self.cln])
            self.fi.label_2.setText(self.ln["fi_label_2"][self.cln])
            self.fi.btn_importManual.setText(self.ln["fi_btn_importManual"][self.cln])
            self.fi.btn_importManual.setToolTip(self.ln["fi_btn_import_cancel_ttp"][self.cln])
            self.fi.btn_import_cancel.setText(self.ln["btn_cancel"][self.cln])
            self.fi.btn_import_cancel.setToolTip(self.ln["fi_btn_import_cancel_ttp"][self.cln])
            self.fi.manualNumber.setToolTip(self.ln["fi_manualNumber_ttp"][self.cln])
        except:
            log.exception("")
        try:
            self.frOM.label.setText(self.ln["frm_label"][self.cln])
            self.frOM.label_2.setText(self.ln["frm_label_2"][self.cln])
            self.frOM.generate_num.setToolTip(self.ln["frm_generate_num"][self.cln])
            self.frOM.generate_count.setToolTip(self.ln["frm_generate_count"][self.cln])
            self.frOM.btn_g_ok.setText(self.ln["frm_btn_g_ok"][self.cln])
            self.frOM.btn_g_ok.setToolTip(self.ln["frm_btn_g_ok_ttp"][self.cln])
            self.frOM.btn_g_cancel.setText(self.ln["btn_cancel"][self.cln])
            self.frOM.btn_g_cancel.setToolTip(self.ln["frm_btn_g_cancel_ttp"][self.cln])
        except:
            log.exception("")
        # try:
        #     self.ui.retranslateUi(MainWindow=self.MainWindow)
        # except:
        #     log.exception("")
        # try:
        #     self.fia.retranslateUi(self.formQImport)
        # except:
        #     log.exception("")
        # try:
        #     self.fi.retranslateUi(self.formQImport1)
        # except:
        #     log.exception("")
        # try:
        #     self.frOM.retranslateUi(self.generateForm)
        # except:
        #     log.exception("")

    def userChck(self):
        try:
            self.userStatus = NetWork(step=2, user=self.__LICENS__)
            self.userStatus.start()
            self.userStatus.Checker.connect(self.userChecker)
        except:
            log.exception("usr check")

    def checkVer(self, value):
        try:
            if value[0] != "last version":
                ver = value[0]
                link = value[1]
                self.msgError(
                    fr"""<html><head/><body><p align="center">نسخه جدید ({ver}) برنامه در دسترس است</p><p align="center">لطفا آن را <a href="{
                        link}"><span style=" text-decoration: underline; color:#0000ff;">دانلود</span></a> و نصب کنید</p></body></html>""",
                    colorf="#034a0d")
        except:
            pass

    def maxmin(self):
        if self.ui.btn_maxmin.text() == '类':
            self.MainWindow.showMaximized()
            self.ui.btn_maxmin.setText('缾')
        elif self.ui.btn_maxmin.text() == '缾':
            self.MainWindow.setWindowState(Qt.WindowNoState)
            self.ui.btn_maxmin.setText('类')

    def showNumberList(self, commandSQL, focus=0):
        try:
            # QApplication.processEvents()
            global db
            db = QSqlDatabase.addDatabase("QSQLITE")
            db.setDatabaseName(self.dbPath)
            db.open()
            # projectModel = QSqlQueryModel()
            self.projectModel = ColorfullSqlQueryModel()
            self.projectModel.setQuery(commandSQL, db)
            tel = self.ln["tb_header_tel"][self.cln]
            st = self.ln["tb_header_st"][self.cln]
            ress = self.ln["tb_header_ress"][self.cln]
            self.projectModel.setHeaderData(0, Qt.Horizontal, tel)
            self.projectModel.setHeaderData(1, Qt.Horizontal, st)
            self.projectModel.setHeaderData(2, Qt.Horizontal, ress)
            self.ui.tableview_numbers.setModel(self.projectModel)
            self.rowCount = self.projectModel.rowCount()
            # self.tableResult = projectModel
            red = []
            green = []
            for i in range(self.rowCount):
                res = self.projectModel.record(i).value("res")
                if res == '☑':
                    green.append(i)
                elif res == '☒':
                    red.append(i)
            self.projectModel.setRowsToBeColored(red=red, green=green)
            if focus != 0:
                self.index = self.projectModel.index(focus, 2)
                if (self.index.isValid()):
                    self.ui.tableview_numbers.scrollTo(self.index)
                    self.ui.tableview_numbers.selectRow(focus)
                    log.debug("scroll")
            # QApplication.processEvents()
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(fr"{e.message}")
                errormsg = e.message
            else:
                log.debug(e)
                errormsg = e
            self.msgError(infor=errormsg)

    def Time(self):
        tz = timezone('Asia/Tehran')
        timeZ = dt.now(tz)
        # last_time = int(time.time())   ## now timestamp
        timeZ = timeZ.strftime("%Y%m%d%H%M%S")
        return timeZ

    def ListLoader(self, path):
        self.ui.btn_export.setEnabled(False)
        if path:
            NUMBERS = []
            type = path.split('.')[-1]
            if type == 'csv':
                with open(path, 'r+') as csvF:
                    numbers = csv.reader(csvF)
                    for number in numbers:
                        for num in number:
                            try:
                                self.areaCode = int(self.ui.areaCode.text())
                            except:
                                pass
                            try:
                                n = int(num)
                                if len(str(num)) >= 9:
                                    s98 = re.compile(fr"^{self.areaCode}", re.I)
                                    s0 = re.compile('^0', re.I)
                                    if s98.search(num):
                                        pass
                                    elif s0.search(num):
                                        num = re.sub('^0', fr"{self.areaCode}", num)
                                    else:
                                        num = fr"{self.areaCode}{num}"
                                    n = int(num)
                                    NUMBERS.append(n)
                            except:
                                continue
            elif type == 'xlsx' or type == 'xls':
                try:
                    xlrd.xlsx.ensure_elementtree_imported(False, None)
                    xlrd.xlsx.Element_has_iter = True
                except:
                    pass
                wb = xlrd.open_workbook(path)
                sheet = wb.sheet_by_index(0)
                for c in range(sheet.ncols):
                    for r in range(sheet.nrows):
                        nume = sheet.cell_value(r, c)
                        try:
                            self.areaCode = int(self.ui.areaCode.text())
                        except:
                            pass
                        try:
                            num = str(int(nume))
                            if len(str(num)) >= 9:
                                s98 = re.compile(fr"^{self.areaCode}", re.I)
                                s0 = re.compile('^0', re.I)
                                if s98.search(num):
                                    pass
                                elif s0.search(num):
                                    num = re.sub('^0', fr"{self.areaCode}", num)
                                else:
                                    num = fr"{self.areaCode}{num}"
                                n = int(num)
                                NUMBERS.append(n)
                        except:
                            continue
            NUMBERS = set(NUMBERS)
            self.ui.lcdNumber_allCount.display(len(NUMBERS))
            try:
                global TableNow
                try:
                    with sqlite3.connect(fr"{self.dbPath}") as dbi:
                        log.debug("Connected to Database")
                        TableNow = self.Time()
                        table = fr"CREATE TABLE IF NOT EXISTS `{
                            TableNow}` (num INT PRIMARY KEY NOT NULL, status VARCHAR(50), res VARCHAR(12))"
                        dbi.execute(table)
                        log.debug("Table OK")
                        i = 1
                        for num in NUMBERS:
                            insert = fr"INSERT INTO `{TableNow}` (num,status) VALUES ('{num}','')"
                            dbi.execute(insert)
                            i += 1
                        dbi.commit()
                except:
                    try:
                        db.close()
                    except:
                        log.debug("error db")
                    try:
                        dbi.close()
                    except:
                        log.debug("error dbi", exc_info=True)
                    os.remove(self.dbPath)
                    with sqlite3.connect(fr"{self.dbPath}") as dbi:
                        log.debug("Connected to Database")
                        TableNow = self.Time()
                        table = fr"CREATE TABLE IF NOT EXISTS `{
                            TableNow}` (num INT PRIMARY KEY NOT NULL, status VARCHAR(50), res VARCHAR(12))"
                        dbi.execute(table)
                        log.debug("Table OK")
                        i = 1
                        for num in NUMBERS:
                            insert = fr"INSERT INTO `{TableNow}` (num,status) VALUES ('{num}','')"
                            dbi.execute(insert)
                            i += 1
                        dbi.commit()
                self.ui.LogBox.clear()
                self.ui.LogBox.appendPlainText("--- Numbers entered successfully ---")
                self.showNumberList(commandSQL=fr"select * from `{TableNow}`")
                self.ui.btn_clear.setEnabled(True)
            except:
                self.msgError(self.ln["listloader_err"][self.cln])
            try:
                dbi.close()
            except:
                pass
        else:
            log.debug("Not Selected File!")
            pass

    def msgError(self, errorText='مشکلی پیش آمده است !!!', icon='', colorf="#ff0000"):
        box = QMessageBox()
        if icon == '':
            box.setIcon(QMessageBox.Warning)
        else:
            box.setIcon(QMessageBox.Information)
        box.setWindowTitle('ارور')
        icon = QIcon()
        icon.addPixmap(QPixmap(":/main/icon.ico"), QIcon.Normal, QIcon.Off)
        box.setWindowIcon(icon)
        box.setText(errorText)
        box.setStandardButtons(QMessageBox.Yes)
        buttonY = box.button(QMessageBox.Yes)
        buttonY.setText(self.ln["msgerr_ok"][self.cln])
        box.setStyleSheet("""QMessageBox{\n
                          background-color:    #d9c9a3    ;\n
                          border: 3px solid   #ff0000  ;\n
                          border-radius:5px;\n
                          }\n
                          QLabel{\n
                          color:   %s  ;\n
                          font: 12pt \"Arial\";\n
                          font-weight: bold;\n
                          border:no;\n
                          }\n
                          \n
                          QPushButton:hover:!pressed\n
                          {\n
                            border: 2px dashed rgb(255, 85, 255);\n
                              background-color:  #e4e7bb ;\n
                              color:  #9804ff ;\n
                          }\n
                          QPushButton{\n
                          background-color:  #a2fdc1 ;\n
                          font: 12pt \"Arial\";\n
                          font-weight: bold;\n
                              color:  #ff0000 ;\n
                          border: 2px solid  #8b00ff ;\n
                          border-radius: 8px;\n
                          }""" % colorf)
        box.setWindowFlags(box.windowFlags() | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        box.exec_()

    def lcdNumber_reviewed(self, counter):
        self.reviewedCount = counter
        if not self.stopProgress:
            self.ui.lcdNumber_reviewed.display(counter)

    def lcdNumber_wa(self, value):
        if not self.stopProgress:
            self.ui.lcdNumber_wa.display(value)

    def lcdNumber_nwa(self, value):
        if not self.stopProgress:
            self.ui.lcdNumber_nwa.display(value)

    def programLog(self, log):
        if not self.stopProgress:
            self.ui.LogBox.appendPlainText(log)
            self.ui.LogBox.moveCursor(QTextCursor.End)

    def waINS(self, number):
        """
        Update database to mark a number as successfully processed.
        Different status indicators for different operations.
        """
        log.debug(number)
        if db.open():
            query = QSqlQuery()
            currentIndex = self.ui.start_tab.currentIndex()
            if currentIndex == 0:
                query.exec_(fr"update `{TableNow}` set status = '✓', res = '☑' where num = '{number}'")
            elif currentIndex == 1:
                query.exec_(fr"update `{TableNow}` set status = '✓✓', res = '☑' where num = '{number}'")
            elif currentIndex == 2:
                query.exec_(fr"update `{TableNow}` set status = '✓✓✓', res = '☑' where num = '{number}'")
            elif currentIndex == 3:
                query.exec_(fr"update `{TableNow}` set status = '✓✓✓✓', res = '☑' where num = '{number}'")
            self.showNumberList(commandSQL=fr"select * from `{TableNow}`", focus=self.reviewedCount)
        else:
            log.debug("wa Db Not Open")

    def nwaINS(self, number):
        """
        Update database to mark a number as unsuccessfully processed.
        Different status indicators for different operations.
        """
        log.debug(number)
        if db.open():
            query = QSqlQuery()
            currentIndex = self.ui.start_tab.currentIndex()
            if currentIndex == 0:
                query.exec_(fr"update `{TableNow}` set status = '✓', res = '☒' where num = '{number}'")
            elif currentIndex == 1:
                query.exec_(fr"update `{TableNow}` set status = '✓✓', res = '☒' where num = '{number}'")
            elif currentIndex == 2:
                query.exec_(fr"update `{TableNow}` set status = '✓✓✓', res = '☒' where num = '{number}'")
            elif currentIndex == 3:
                query.exec_(fr"update `{TableNow}` set status = '✓✓✓✓', res = '☒' where num = '{number}'")
            self.showNumberList(commandSQL=fr"select * from `{TableNow}`", focus=self.reviewedCount)
        else:
            log.debug("nwa Db Not Open")

    def EndWork(self, msg=''):
        if not self.stopProgress:
            self.ui.btn_start.setEnabled(True)
            self.ui.btn_stop.setEnabled(False)
            self.ui.btn_import.setEnabled(True)
            self.ui.btn_gnarate.setEnabled(True)
            self.ui.start_tab.setEnabled(True)
            self.ui.btn_export.setEnabled(True)
            self.ui.btn_clear.setEnabled(True)
            try:
                self.ui.LogBox.appendPlainText(msg)
            except Exception as e:
                if hasattr(e, 'message'):
                    log.exception(fr"{e.message}")
                    errormsg = e.message
                else:
                    log.debug(e)
                    errormsg = e
                self.msgError(fr"{errormsg}")

    def stop_progress(self):
        """
        Stop the currently running thread operation.
        Handles stopping of all operation types: Analyze, Message, Image, and Combined Media.
        """
        log.debug("stop")
        self.EndWork()
        self.stopProgress = True
        entText = "-- Stop running --"
        self.ui.LogBox.appendPlainText(entText)
        try:
            currentIndex = self.ui.start_tab.currentIndex()
            if currentIndex == 0:
                self.AnalyzThread.stop()
            elif currentIndex == 1:
                self.MsgThread.stop()
            elif currentIndex == 2:
                self.ImgThread.stop()
            elif currentIndex == 3:
                self.CombinedThread.stop()
        except Exception as e:
            if hasattr(e, 'message'):
                log.debug(e.message)
                errormsg = e.message
            else:
                log.debug(e)
                errormsg = e
            self.msgError(fr"{errormsg}")

    def AnalyzNum(self):
        try:
            if db.open():
                # QApplication.processEvents()
                log.debug("Analyz OK")
                query = QSqlQuery()
                query.exec_(fr"select * from `{TableNow}` where status = ''")
                numList = []
                while query.next():
                    num = query.value(0)
                    numList.append(num)
                self.AnalyzThread = Web(counter_start=0, step='A', numList=numList, Remember=self.RememberLogin)
                self.AnalyzThread.start()
                log.debug("send start command for browser")
                self.AnalyzThread.lcdNumber_reviewed.connect(self.lcdNumber_reviewed)
                self.AnalyzThread.lcdNumber_wa.connect(self.lcdNumber_wa)
                self.AnalyzThread.lcdNumber_nwa.connect(self.lcdNumber_nwa)
                self.AnalyzThread.LogBox.connect(self.programLog)
                self.AnalyzThread.wa.connect(self.waINS)
                self.AnalyzThread.nwa.connect(self.nwaINS)
                self.AnalyzThread.EndWork.connect(self.EndWork)
                self.stopProgress = False
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(e.message)
            else:
                log.debug(e)
            self.msgError(self.ln["analyz_err"][self.cln])

    def sendMsg(self, text):
        try:
            if db.open():
                # QApplication.processEvents()
                query = QSqlQuery()
                query.exec_(fr"select * from `{TableNow}` where status = '' or res = '☑'")
                numList = []
                while query.next():
                    num = query.value(0)
                    numList.append(num)
                sleepMin = self.ui.sleepMin.text()
                sleepMax = self.ui.sleepMax.text()
                if sleepMin != '':
                    sleepMin = int(sleepMin)
                else:
                    sleepMin = 3
                if sleepMax != '':
                    sleepMax = int(sleepMax)
                else:
                    sleepMax = 6
                self.MsgThread = Web(counter_start=0, step='M', numList=numList, sleepMin=sleepMin, sleepMax=sleepMax,
                                     text=text, Remember=self.RememberLogin)
                self.MsgThread.start()
                self.MsgThread.lcdNumber_reviewed.connect(self.lcdNumber_reviewed)
                self.MsgThread.lcdNumber_wa.connect(self.lcdNumber_wa)
                self.MsgThread.lcdNumber_nwa.connect(self.lcdNumber_nwa)
                self.MsgThread.LogBox.connect(self.programLog)
                self.MsgThread.wa.connect(self.waINS)
                self.MsgThread.nwa.connect(self.nwaINS)
                self.MsgThread.EndWork.connect(self.EndWork)
                self.stopProgress = False
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(e.message)
            else:
                log.debug(e)
            self.msgError(self.ln["msg_err"][self.cln])

    def sendImg(self, path, caption=''):
        """
        Send images to a list of WhatsApp numbers.
        
        Args:
            path: Path to the image file
            caption: Optional caption for the image
        """
        try:
            if db.open():
                # QApplication.processEvents()
                query = QSqlQuery()
                query.exec_(fr"select * from `{TableNow}` where status = '' or res = '☑'")
                numList = []
                while query.next():
                    num = query.value(0)
                    numList.append(num)
                sleepMin = self.ui.sleepMin_I.text()
                sleepMax = self.ui.sleepMax_I.text()
                if sleepMin != '':
                    sleepMin = int(sleepMin)
                else:
                    sleepMin = 3
                if sleepMax != '':
                    sleepMax = int(sleepMax)
                else:
                    sleepMax = 6
                self.ImgThread = Web(counter_start=0, step='I', numList=numList, sleepMin=sleepMin, sleepMax=sleepMax,
                                     text=caption, path=path, Remember=self.RememberLogin)
                self.ImgThread.start()
                self.ImgThread.lcdNumber_reviewed.connect(self.lcdNumber_reviewed)
                self.ImgThread.lcdNumber_wa.connect(self.lcdNumber_wa)
                self.ImgThread.lcdNumber_nwa.connect(self.lcdNumber_nwa)
                self.ImgThread.LogBox.connect(self.programLog)
                self.ImgThread.wa.connect(self.waINS)
                self.ImgThread.nwa.connect(self.nwaINS)
                self.ImgThread.EndWork.connect(self.EndWork)
                self.stopProgress = False
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(e.message)
            else:
                log.debug(e)
            self.msgError(self.ln["img_err"][self.cln])

    def sendCombined(self, text='', img_path='', video_path=''):
        """
        Send combined media (text, image, and video) to a list of WhatsApp numbers.
        Sends media one by one with humanized delays to avoid being blocked.
        
        Args:
            text: Optional text message
            img_path: Optional path to image file
            video_path: Optional path to video file
        """
        try:
            if db.open():
                query = QSqlQuery()
                query.exec_(fr"select * from `{TableNow}` where status = '' or res = '☑'")
                numList = []
                while query.next():
                    num = query.value(0)
                    numList.append(num)
                
                # Get sleep intervals
                sleepMin = self.ui.sleepMin_C.text() if hasattr(self.ui, 'sleepMin_C') else '3'
                sleepMax = self.ui.sleepMax_C.text() if hasattr(self.ui, 'sleepMax_C') else '6'
                if sleepMin != '':
                    sleepMin = int(sleepMin)
                else:
                    sleepMin = 3
                if sleepMax != '':
                    sleepMax = int(sleepMax)
                else:
                    sleepMax = 6
                
                # Get media delay
                media_delay = self.ui.mediaDelay.text() if hasattr(self.ui, 'mediaDelay') else '3'
                if media_delay != '':
                    media_delay = int(media_delay)
                else:
                    media_delay = 3
                
                # Create and start the combined media thread
                self.CombinedThread = Web(
                    counter_start=0, 
                    step='C',  # Combined media step
                    numList=numList, 
                    sleepMin=sleepMin, 
                    sleepMax=sleepMax,
                    text=text,  # Text message
                    path=img_path,  # Image path
                    video_path=video_path,  # Video path
                    media_delay=media_delay,  # Delay between media types
                    Remember=self.RememberLogin
                )
                self.CombinedThread.start()
                
                # Connect signals
                self.CombinedThread.lcdNumber_reviewed.connect(self.lcdNumber_reviewed)
                self.CombinedThread.lcdNumber_wa.connect(self.lcdNumber_wa)
                self.CombinedThread.lcdNumber_nwa.connect(self.lcdNumber_nwa)
                self.CombinedThread.LogBox.connect(self.programLog)
                self.CombinedThread.wa.connect(self.waINS)
                self.CombinedThread.nwa.connect(self.nwaINS)
                self.CombinedThread.EndWork.connect(self.EndWork)
                self.stopProgress = False
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(e.message)
            else:
                log.exception(e)
            self.msgError(self.ln["combined_err"][self.cln])

    def btnStatus(self, status='l'):
        '''
        disable or enable btns after strat app work
        '''
        if status == 'l':
            self.ui.lcdNumber_nwa.display(0)
            self.ui.lcdNumber_wa.display(0)
            self.ui.lcdNumber_reviewed.display(0)
            self.ui.LogBox.clear()
            self.ui.btn_start.setEnabled(False)
            self.ui.btn_stop.setEnabled(True)
            self.ui.btn_import.setEnabled(False)
            self.ui.btn_clear.setEnabled(False)
            self.ui.btn_gnarate.setEnabled(False)
            self.ui.start_tab.setEnabled(False)

    def userChecker(self, value):
        # self.User = value
        self.User = True
        return self.User

    def qthreadInsert(self, value):
        try:
            self.insert.stop()
        except:
            pass

    def StarT(self):
        try:
            self.userChck()
        except:
            pass
        self.RememberLogin = True

        log.info("Start")
        # Net = self.ConnectionCheck()
        Net = True
        try:
            log.debug(fr"{Net} {self.User}")
            if db.open():
                if Net:
                    if self.User:
                        currentIndex = self.ui.start_tab.currentIndex()
                        if currentIndex == 0:
                            self.btnStatus()
                            self.ui.LogBox.appendPlainText(fr"-- Start analysis --")
                            self.AnalyzNum()
                        elif currentIndex == 1:
                            log.debug("message Tab")
                            text = self.ui.textMSG.toPlainText()
                            log.debug(text)
                            if text != '':
                                self.btnStatus()
                                self.ui.LogBox.appendPlainText(fr"-- Start Send Message --")
                                self.sendMsg(text)
                            else:
                                self.msgError(self.ln["inputxt_err"][self.cln])
                        elif currentIndex == 2:
                            log.debug('image tab')
                            if self.p != '':
                                caption = self.ui.caption.toPlainText()
                                self.ui.LogBox.appendPlainText(fr"-- Start Send Image --")
                                self.sendImg(path=self.p, caption=caption)
                                self.btnStatus()
                            else:
                                self.msgError(self.ln["inputimg_err"][self.cln])
                        elif currentIndex == 3:
                            log.debug('combined media tab')
                            # Get text, image, and video from UI
                            combined_text = self.ui.combinedTextMSG.toPlainText() if hasattr(self.ui, 'combinedTextMSG') else ''
                            combined_img = self.combined_img_path if self.combined_img_path else ''
                            combined_video = self.v if self.v else ''
                            
                            # Check if at least one media type is provided
                            if combined_text or combined_img or combined_video:
                                self.btnStatus()
                                self.ui.LogBox.appendPlainText(fr"-- Start Send Combined Media --")
                                self.sendCombined(text=combined_text, img_path=combined_img, video_path=combined_video)
                            else:
                                # Show error if no media is selected
                                error_msg = "Please select at least one media type (text, image, or video)"
                                if self.cln == 'fa':
                                    error_msg = "لطفاً حداقل یک نوع رسانه (متن، تصویر یا ویدیو) را انتخاب کنید"
                                self.msgError(error_msg)
                        else:
                            self.msgError()
                        if not self.RememberLogin:
                            lisT = os.listdir('temp')
                            import shutil
                            for f in lisT:
                                try:
                                    if f == 'temporary.data':
                                        continue
                                    os.remove(fr"temp/{f}")
                                except:
                                    try:
                                        os.rmdir(fr"temp/{f}")
                                    except:
                                        shutil.rmtree(fr"temp/{f}")
                                        continue
                                    continue
                    else:
                        self.msgError(self.ln["per_err"][self.cln], colorf='#1b6900')
                else:
                    self.msgError(self.ln["net_err"][self.cln])
        except:
            self.msgError(self.ln["ldlist_err"][self.cln])

    def export(self):
        try:
            if db.open():
                DeskTop = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
                appName = self.ui.label_appName.text()
                if not os.path.isdir(f'{DeskTop}/{appName}'):
                    os.mkdir(f'{DeskTop}/{appName}')
                query = QSqlQuery()
                query.exec_(fr"select * from `{TableNow}`")
                while query.next():
                    number = query.value(0)
                    status = query.value(1)
                    res = query.value(2)
                    FileName = "Export-"
                    if status == '✓':
                        FileName = 'Analyz-'
                    elif status == '✓✓':
                        FileName = 'SentMSG-'
                    elif status == '✓✓✓':
                        FileName = 'SentIMG-'
                    elif status == '✓✓✓✓':
                        FileName = 'SentCombined-'
                    else:
                        continue
                    if res == '☑':
                        with open(fr"{DeskTop}\{appName}\{FileName}{TableNow}.csv", 'a+', encoding='utf8') as cSv:
                            writer = csv.writer(cSv, delimiter=';', quotechar='"', quoting=csv.QUOTE_ALL,
                                                lineterminator='\n')
                            writer.writerow([fr"{number}"])
                            # cSv.write(fr"{number}\n")
                self.msgError(errorText=self.ln["export_sucs"][self.cln], icon='Information', colorf="#214917")
        except Exception as e:
            if hasattr(e, 'message'):
                log.exception(e.message)
                errormsg = e.message
            else:
                log.debug(e)
                errormsg = e
            self.msgError(self.ln["export_err"][self.cln])

    def initGenerate(self):
        log.debug("init Generate")
        from generate import Ui_Form
        self.frOM = Ui_Form()
        self.generateForm = QDialog()
        self.generateForm.setModal(True)
        self.generateForm.setWindowFlags(self.generateForm.windowFlags() | Qt.FramelessWindowHint)
        self.generateForm.setAttribute(Qt.WA_TranslucentBackground)
        icon = QIcon()
        icon.addPixmap(QPixmap(":/main/icon.ico"), QIcon.Normal, QIcon.Off)
        self.generateForm.setWindowIcon(icon)
        self.frOM.setupUi(self.generateForm)
        self.frOM.generate_num.setValidator(self.validator)
        self.frOM.generate_num.setMaxLength(10)
        self.frOM.generate_count.setValidator(self.validator)
        self.frOM.generate_count.setMaxLength(5)
        self.frOM.btn_g_ok.setFocus()
        self.frOM.btn_g_cancel.clicked.connect(self.generateForm.close)
        self.frOM.btn_g_ok.clicked.connect(self.importGenerate)

    def generate(self):
        log.debug("btn generate")
        self.languageSet()
        self.generateForm.show()

    def importGenerate(self):
        firstNumber = self.frOM.generate_num.text()
        RangeNum = self.frOM.generate_count.text()
        if RangeNum == '':
            RangeNum = 10
        if firstNumber != '':
            if not len(firstNumber) < 9:
                path = fr"temp\generate-{self.Time()}.csv"
                log.debug("Generated: %s, Path: %s", firstNumber, path)
                for i in range(int(RangeNum)):
                    with open(fr"{path}", 'a+') as g:
                        writer = csv.writer(g, delimiter=';', quotechar='"', quoting=csv.QUOTE_ALL,
                                            lineterminator='\n')
                        writer.writerow([fr"{firstNumber}"])
                    firstNumber = int(firstNumber) + 1
                    # log.debug(firstNumber)
                self.generateForm.close()
                self.ListLoader(path)
                self.msgError(errorText=self.ln["listcreate_sucs"][self.cln], icon='Information', colorf="#214917")
                os.remove(path)
            else:
                self.msgError(self.ln["num_valid"][self.cln])
        else:
            self.msgError(self.ln["generate_err"][self.cln])

    def initImport(self):
        if self.cv == 0:
            self.cv = 1
            self.checkVERSION = NetWork(step=1, version=self.__VERSION__)
            self.checkVERSION.start()
            self.checkVERSION.cuurentVersion.connect(self.checkVer)
        from importNumber import Ui_Form
        self.fi = Ui_Form()
        self.formQImport1 = QDialog()
        self.formQImport1.setModal(True)
        self.formQImport1.setWindowFlags(self.formQImport1.windowFlags() | Qt.FramelessWindowHint)
        self.formQImport1.setAttribute(Qt.WA_TranslucentBackground)
        self.fi.setupUi(self.formQImport1)
        icon = QIcon()
        icon.addPixmap(QPixmap(":/main/icon.ico"), QIcon.Normal, QIcon.Off)
        self.formQImport1.setWindowIcon(icon)
        self.fi.btn_import_cancel.clicked.connect(self.formQImport1.close)
        self.fi.btn_importFile.clicked.connect(self.btn_import)
        self.fi.btn_importManual.clicked.connect(self.importManual)

    def importer(self):
        self.languageSet()
        self.formQImport1.show()

    def btn_import(self):
        options = QFileDialog.Options()
        UserDesk = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        num_path, _ = QFileDialog.getOpenFileName(caption="", directory=UserDesk,
                                                  filter="Excel Files (*.xlsx | *.xls | *.csv)", options=options)
        try:
            if num_path:
                self.formQImport1.close()
        except:
            pass
        self.ListLoader(num_path)

    def importManual(self):
        nums = self.fi.manualNumber.toPlainText()
        if nums != '':
            try:
                numLine = nums.split('\n')
                numLine = set(numLine)
                log.debug(numLine)
                path = fr"temp\manualNumber-{self.Time()}.csv"
                for num in numLine:
                    if num == '':
                        continue
                    num = int(num)
                    with open(fr"{path}", 'a+') as g:
                        writer = csv.writer(g, delimiter=';', quotechar='"', quoting=csv.QUOTE_ALL,
                                            lineterminator='\n')
                        writer.writerow([fr"{num}"])
                self.formQImport1.close()
                self.ListLoader(path)
                self.msgError(errorText=self.ln["load_sucs"][self.cln], icon='Information', colorf="#214917")
                os.remove(path)
            except:
                self.msgError(self.ln["num_load_err"][self.cln])
        else:
            self.msgError(self.ln["slctnums_err"][self.cln])

    def initAccountList(self):
        from accuonts import Ui_Form
        self.fia = Ui_Form()
        self.formQImport = QDialog()
        self.formQImport.setModal(True)
        self.formQImport.setWindowFlags(self.formQImport.windowFlags() | Qt.FramelessWindowHint)
        self.formQImport.setAttribute(Qt.WA_TranslucentBackground)
        self.fia.setupUi(self.formQImport)
        icon = QIcon()
        icon.addPixmap(QPixmap(":/main/icon.ico"), QIcon.Normal, QIcon.Off)
        self.formQImport.setWindowIcon(icon)
        self.fia.btn_import_cancel.clicked.connect(self.formQImport.close)
        try:
            if not os.path.exists('./temp/cache'):
                os.makedirs('temp/cache/')
        except:
            os.makedirs('./temp/cache/')
        cacheList = os.listdir('temp/cache/')
        log.debug(cacheList)
        self.modelAcc = TableModel(cacheList)
        self.fia.accountsTable.setModel(self.modelAcc)
        # self.rowCount = self.modelAcc.rowCount()
        # self.fia.btn_importaccount.clicked.connect(self.addAccounts)
        # self.fia.btn_importaccount.setEnabled(False)
        self.fia.btn_importaccount.clicked.connect(lambda: self.msgError(
            errorText=self.ln["undefine_feature"][self.cln], icon="", colorf="#0013ff"))

    def accountsList(self):
        self.languageSet()
        self.formQImport.show()

    def addAccounts(self):
        '''
        Add new account to my account list , with get text account name from user
        '''
        newaccountName = self.fia.btn_addnewtel.text()
        if newaccountName != '':
            self.addAccount = Web(step='Add', path=newaccountName, Remember=True)
            self.addAccount.start()
        else:
            self.msgError(self.ln["acc_num"][self.cln])

    def clearList(self):
        try:
            log.debug("table reset")
            self.projectModel.deleteLater()
        except:
            pass

    def selectIMG(self):
        """
        Opens file dialog to select an image file for sending.
        Displays a thumbnail preview of the selected image.
        """
        options = QFileDialog.Options()
        UserDesk = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        img_path, _ = QFileDialog.getOpenFileName(caption="", directory=UserDesk,
                                                  filter="Image Files (*.jpg | *.jpeg | *.png)", options=options)
        self.p = img_path
        try:
            if img_path:
                log.debug(img_path)
                imgName = img_path.split('/')[-1]
                img = QPixmap(img_path)
                img1 = img.scaled(120, 120, Qt.KeepAspectRatio)
                self.ui.imgShow.setPixmap(img1)
                self.ui.imgName.setText(imgName)
        except:
            pass

    def selectVideo(self):
        """
        Opens file dialog to select a video file for combined media sending.
        Displays the video file name.
        """
        options = QFileDialog.Options()
        UserDesk = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        video_path, _ = QFileDialog.getOpenFileName(caption="", directory=UserDesk,
                                                    filter="Video Files (*.mp4 | *.avi | *.mov | *.3gp)", options=options)
        self.v = video_path
        try:
            if video_path:
                log.debug(video_path)
                videoName = video_path.split('/')[-1]
                self.ui.videoName.setText(videoName)
        except:
            pass

    def selectCombinedIMG(self):
        """
        Opens file dialog to select an image file for combined media sending.
        Displays a thumbnail preview of the selected image.
        """
        options = QFileDialog.Options()
        UserDesk = os.path.join(os.path.join(os.environ['USERPROFILE']), 'Desktop')
        img_path, _ = QFileDialog.getOpenFileName(caption="", directory=UserDesk,
                                                  filter="Image Files (*.jpg | *.jpeg | *.png)", options=options)
        self.combined_img_path = img_path
        try:
            if img_path:
                log.debug(img_path)
                imgName = img_path.split('/')[-1]
                img = QPixmap(img_path)
                img1 = img.scaled(80, 80, Qt.KeepAspectRatio)
                self.ui.combinedImgShow.setPixmap(img1)
                self.ui.combinedImgName.setText(imgName)
        except:
            pass

    def ConnectionCheck(self, url='https://www.whatsapp.com/', timeout=5):
        try:
            req = requests.get(url, timeout=timeout)
            req.raise_for_status()
            return True
        except requests.HTTPError as e:
            log.debug("Checking internet connection failed, status code {0}.".format(
                e.response.status_code), exc_info=True)
            return False
        except requests.ConnectionError:
            log.debug("No internet connection available.", exc_info=True)
            return False


class myQMainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.oldPos = self.pos()

    def center(self):
        qr = self.frameGeometry()
        cp = QDesktopWidget().availableGeometry().center()
        qr.moveCenter(cp)
        self.move(qr.topLeft())

    def mousePressEvent(self, event):
        self.oldPos = event.globalPos()

    def mouseMoveEvent(self, event):
        delta = QPoint(event.globalPos() - self.oldPos)
        self.move(self.x() + delta.x(), self.y() + delta.y())
        self.oldPos = event.globalPos()


class LoadingText(QMessageBox):
    def __init__(self, timeout=3, parent=None):
        super(LoadingText, self).__init__(parent)
        self.setWindowTitle("Loading...")
        self.setWindowFlags(Qt.WindowStaysOnTopHint | Qt.CustomizeWindowHint | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setModal(True)
        self.setStyleSheet('''QLabel{color:#ff0000;}''')
        self.time_to_wait = timeout
        self.setText("wait (closing automatically in {0} secondes.)".format(timeout))
        self.setStandardButtons(QMessageBox.NoButton)
        self.timer = QTimer(self)
        self.timer.setInterval(1000)
        self.timer.timeout.connect(self.changeContent)
        self.timer.start()

    def changeContent(self):
        self.time_to_wait -= 1
        self.setText("wait (closing automatically in {0} secondes.)".format(self.time_to_wait))
        if self.time_to_wait <= 0:
            self.close()

    def closeEvent(self, event):
        self.timer.stop()
        event.accept()


class ColorfullSqlQueryModel(QSqlQueryModel):
    def __init__(self, dbcursor=None):
        super(ColorfullSqlQueryModel, self).__init__()
        self.red = []
        self.green = []

    def setRowsToBeColored(self, red=None, green=None):
        if red != None:
            self.red = red
        if green != None:
            self.green = green

    def data(self, index, role):
        row = index.row()
        if role == Qt.BackgroundRole and row in self.red:
            return QBrush(QColor('#FC500B'))
        if role == Qt.BackgroundRole and row in self.green:
            return QBrush(QColor('#AEF77E'))
        return QSqlQueryModel.data(self, index, role)


class NetWork(QThread):
    cuurentVersion = pyqtSignal(object)
    Checker = pyqtSignal(bool)

    def __init__(self, parent=None, step=0, version=None, user=None, pw=0):
        super(NetWork, self).__init__(parent)
        self.version = version
        self.step = step
        self.user = user
        self.pw = pw

    def Time(self):
        tz = timezone('Asia/Tehran')
        timeZ = dt.now(tz)
        # last_time = int(time.time())   ## now timestamp
        timeZ = timeZ.strftime("%Y%m%d%H%M%S")
        return timeZ

    def STATUS(self, user=None, pw=0):
        self.Checker.emit(True)
        return ''

    def insertMember(self, version):
        pass

    def run(self):
        if self.step == 0:
            self.insertMember(self.version)
        elif self.step == 1:
            pass
            # self.checkVersion(self.version)
        elif self.step == 2:
            self.STATUS(user=self.user, pw=self.pw)

    def stop(self):
        log.debug('terminate thread')
        self.terminate()


class TableModel(QAbstractTableModel):
    def __init__(self, data):
        super(TableModel, self).__init__()
        self._data = data

    def data(self, index, role):
        if role == Qt.DisplayRole:
            return self._data[index.row()]

    def rowCount(self, index):
        return len(self._data)

    def columnCount(self, index):
        return 1

    def headerData(self, section, orientation, role):

        if role == Qt.DisplayRole:
            return "*"


if __name__ == '__main__':
    run = Main()
    # from multiprocessing import Process
    # p1 = Process(target=Main)
    # srv = NetWork()
    # p2 =Process(target=srv.insertMember,args=('1.0',))
    # p1.start()
    # p2.start()
    # p1.join()
    # p2.join()
