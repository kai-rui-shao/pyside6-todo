# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'todo.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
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
from PySide6.QtWidgets import (QApplication, QComboBox, QHBoxLayout, QLineEdit,
    QListWidget, QListWidgetItem, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QStatusBar, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(321, 500)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lineEdit = QLineEdit(self.centralwidget)
        self.lineEdit.setObjectName(u"lineEdit")
        self.lineEdit.setMinimumSize(QSize(50, 0))

        self.horizontalLayout.addWidget(self.lineEdit)

        self.cbo_priority = QComboBox(self.centralwidget)
        self.cbo_priority.addItem("")
        self.cbo_priority.addItem("")
        self.cbo_priority.addItem("")
        self.cbo_priority.setObjectName(u"cbo_priority")

        self.horizontalLayout.addWidget(self.cbo_priority)

        self.btnAdd = QPushButton(self.centralwidget)
        self.btnAdd.setObjectName(u"btnAdd")

        self.horizontalLayout.addWidget(self.btnAdd)

        self.horizontalLayout.setStretch(0, 6)
        self.horizontalLayout.setStretch(1, 2)
        self.horizontalLayout.setStretch(2, 2)

        self.verticalLayout.addLayout(self.horizontalLayout)

        self.le_search = QLineEdit(self.centralwidget)
        self.le_search.setObjectName(u"le_search")

        self.verticalLayout.addWidget(self.le_search)

        self.combo_filter = QComboBox(self.centralwidget)
        self.combo_filter.setObjectName(u"combo_filter")

        self.verticalLayout.addWidget(self.combo_filter)

        self.listWidget = QListWidget(self.centralwidget)
        self.listWidget.setObjectName(u"listWidget")

        self.verticalLayout.addWidget(self.listWidget)

        self.btnDel = QPushButton(self.centralwidget)
        self.btnDel.setObjectName(u"btnDel")

        self.verticalLayout.addWidget(self.btnDel)

        self.btnClearAll = QPushButton(self.centralwidget)
        self.btnClearAll.setObjectName(u"btnClearAll")

        self.verticalLayout.addWidget(self.btnClearAll)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 321, 33))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.lineEdit.setText("")
        self.lineEdit.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u521b\u5efa\u4efb\u52a1...", None))
        self.cbo_priority.setItemText(0, QCoreApplication.translate("MainWindow", u"\u666e\u901a", None))
        self.cbo_priority.setItemText(1, QCoreApplication.translate("MainWindow", u"\u4e2d\u7b49", None))
        self.cbo_priority.setItemText(2, QCoreApplication.translate("MainWindow", u"\u9ad8\u4f18\u5148\u7ea7", None))

        self.btnAdd.setText(QCoreApplication.translate("MainWindow", u"\u521b\u5efa", None))
        self.le_search.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u641c\u7d22\u4efb\u52a1...", None))
        self.btnDel.setText(QCoreApplication.translate("MainWindow", u"\u5220\u9664\u9009\u4e2d", None))
        self.btnClearAll.setText(QCoreApplication.translate("MainWindow", u"\u4e00\u952e\u6e05\u7a7a", None))
    # retranslateUi

