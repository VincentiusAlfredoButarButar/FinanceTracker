# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'hmm.ui'
##
## Created by: Qt User Interface Compiler version 6.9.2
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QComboBox, QDateEdit,
    QDoubleSpinBox, QGridLayout, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenuBar,
    QPushButton, QSizePolicy, QSpacerItem, QStatusBar,
    QTabWidget, QTableWidget, QTableWidgetItem, QVBoxLayout,
    QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(796, 720)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayoutMain = QVBoxLayout(self.centralwidget)
        self.verticalLayoutMain.setSpacing(8)
        self.verticalLayoutMain.setObjectName(u"verticalLayoutMain")
        self.verticalLayoutMain.setContentsMargins(9, 9, 9, 9)
        self.tabWidget = QTabWidget(self.centralwidget)
        self.tabWidget.setObjectName(u"tabWidget")
        self.tabTransaksi = QWidget()
        self.tabTransaksi.setObjectName(u"tabTransaksi")
        self.verticalLayoutTransaksi = QVBoxLayout(self.tabTransaksi)
        self.verticalLayoutTransaksi.setObjectName(u"verticalLayoutTransaksi")
        self.gridLayoutForm = QGridLayout()
        self.gridLayoutForm.setObjectName(u"gridLayoutForm")
        self.gridLayoutForm.setHorizontalSpacing(10)
        self.gridLayoutForm.setVerticalSpacing(6)
        self.gridLayoutForm.setContentsMargins(0, 0, 0, 0)
        self.Input_Tipe = QComboBox(self.tabTransaksi)
        self.Input_Tipe.addItem("")
        self.Input_Tipe.addItem("")
        self.Input_Tipe.setObjectName(u"Input_Tipe")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.Input_Tipe.sizePolicy().hasHeightForWidth())
        self.Input_Tipe.setSizePolicy(sizePolicy)
        self.Input_Tipe.setMinimumSize(QSize(119, 0))

        self.gridLayoutForm.addWidget(self.Input_Tipe, 0, 4, 1, 1)

        self.Nama_Transaksi = QLabel(self.tabTransaksi)
        self.Nama_Transaksi.setObjectName(u"Nama_Transaksi")

        self.gridLayoutForm.addWidget(self.Nama_Transaksi, 1, 0, 1, 1)

        self.Jumlah = QLabel(self.tabTransaksi)
        self.Jumlah.setObjectName(u"Jumlah")

        self.gridLayoutForm.addWidget(self.Jumlah, 1, 3, 1, 1)

        self.Input_Jumlah = QDoubleSpinBox(self.tabTransaksi)
        self.Input_Jumlah.setObjectName(u"Input_Jumlah")
        sizePolicy.setHeightForWidth(self.Input_Jumlah.sizePolicy().hasHeightForWidth())
        self.Input_Jumlah.setSizePolicy(sizePolicy)
        self.Input_Jumlah.setDecimals(2)
        self.Input_Jumlah.setMaximum(1000000000000.000000000000000)

        self.gridLayoutForm.addWidget(self.Input_Jumlah, 1, 4, 1, 1)

        self.Input_Transaksi = QLineEdit(self.tabTransaksi)
        self.Input_Transaksi.setObjectName(u"Input_Transaksi")
        sizePolicy.setHeightForWidth(self.Input_Transaksi.sizePolicy().hasHeightForWidth())
        self.Input_Transaksi.setSizePolicy(sizePolicy)

        self.gridLayoutForm.addWidget(self.Input_Transaksi, 1, 2, 1, 1)

        self.Tombol_Tambah = QPushButton(self.tabTransaksi)
        self.Tombol_Tambah.setObjectName(u"Tombol_Tambah")
        self.Tombol_Tambah.setMinimumSize(QSize(110, 70))
        self.Tombol_Tambah.setMaximumSize(QSize(110, 23))

        self.gridLayoutForm.addWidget(self.Tombol_Tambah, 0, 5, 3, 1, Qt.AlignVCenter)

        self.Tipe = QLabel(self.tabTransaksi)
        self.Tipe.setObjectName(u"Tipe")

        self.gridLayoutForm.addWidget(self.Tipe, 0, 3, 1, 1)

        self.Input_Tanggal = QDateEdit(self.tabTransaksi)
        self.Input_Tanggal.setObjectName(u"Input_Tanggal")
        sizePolicy.setHeightForWidth(self.Input_Tanggal.sizePolicy().hasHeightForWidth())
        self.Input_Tanggal.setSizePolicy(sizePolicy)
        self.Input_Tanggal.setCalendarPopup(True)

        self.gridLayoutForm.addWidget(self.Input_Tanggal, 0, 2, 1, 1)

        self.Deskripsi = QLabel(self.tabTransaksi)
        self.Deskripsi.setObjectName(u"Deskripsi")

        self.gridLayoutForm.addWidget(self.Deskripsi, 2, 0, 1, 1)

        self.Tanggal = QLabel(self.tabTransaksi)
        self.Tanggal.setObjectName(u"Tanggal")

        self.gridLayoutForm.addWidget(self.Tanggal, 0, 0, 1, 1)

        self.Input_Deskripsi = QLineEdit(self.tabTransaksi)
        self.Input_Deskripsi.setObjectName(u"Input_Deskripsi")
        sizePolicy.setHeightForWidth(self.Input_Deskripsi.sizePolicy().hasHeightForWidth())
        self.Input_Deskripsi.setSizePolicy(sizePolicy)

        self.gridLayoutForm.addWidget(self.Input_Deskripsi, 2, 2, 1, 1)

        self.label = QLabel(self.tabTransaksi)
        self.label.setObjectName(u"label")

        self.gridLayoutForm.addWidget(self.label, 2, 3, 1, 1)

        self.Input_Kategori = QComboBox(self.tabTransaksi)
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.addItem("")
        self.Input_Kategori.setObjectName(u"Input_Kategori")
        sizePolicy.setHeightForWidth(self.Input_Kategori.sizePolicy().hasHeightForWidth())
        self.Input_Kategori.setSizePolicy(sizePolicy)

        self.gridLayoutForm.addWidget(self.Input_Kategori, 2, 4, 1, 1)


        self.verticalLayoutTransaksi.addLayout(self.gridLayoutForm)

        self.horizontalLayoutFilter = QHBoxLayout()
        self.horizontalLayoutFilter.setSpacing(8)
        self.horizontalLayoutFilter.setObjectName(u"horizontalLayoutFilter")
        self.horizontalLayoutFilter.setContentsMargins(0, 0, 0, 0)
        self.Bulan = QLabel(self.tabTransaksi)
        self.Bulan.setObjectName(u"Bulan")

        self.horizontalLayoutFilter.addWidget(self.Bulan)

        self.Input_Bulan = QComboBox(self.tabTransaksi)
        self.Input_Bulan.setObjectName(u"Input_Bulan")
        self.Input_Bulan.setMinimumSize(QSize(85, 0))

        self.horizontalLayoutFilter.addWidget(self.Input_Bulan)

        self.Tipe_2 = QLabel(self.tabTransaksi)
        self.Tipe_2.setObjectName(u"Tipe_2")

        self.horizontalLayoutFilter.addWidget(self.Tipe_2)

        self.Input_Tipe_2 = QComboBox(self.tabTransaksi)
        self.Input_Tipe_2.addItem("")
        self.Input_Tipe_2.addItem("")
        self.Input_Tipe_2.setObjectName(u"Input_Tipe_2")
        self.Input_Tipe_2.setMinimumSize(QSize(85, 0))

        self.horizontalLayoutFilter.addWidget(self.Input_Tipe_2)

        self.horizontalSpacerFilter = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutFilter.addItem(self.horizontalSpacerFilter)

        self.Tombol_Refresh = QPushButton(self.tabTransaksi)
        self.Tombol_Refresh.setObjectName(u"Tombol_Refresh")
        self.Tombol_Refresh.setMinimumSize(QSize(110, 0))

        self.horizontalLayoutFilter.addWidget(self.Tombol_Refresh)


        self.verticalLayoutTransaksi.addLayout(self.horizontalLayoutFilter)

        self.tableWidget = QTableWidget(self.tabTransaksi)
        if (self.tableWidget.columnCount() < 6):
            self.tableWidget.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tableWidget.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tableWidget.setObjectName(u"tableWidget")
        self.tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.tableWidget.setAlternatingRowColors(True)
        self.tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.tableWidget.horizontalHeader().setVisible(True)
        self.tableWidget.horizontalHeader().setCascadingSectionResizes(False)
        self.tableWidget.horizontalHeader().setDefaultSectionSize(126)

        self.verticalLayoutTransaksi.addWidget(self.tableWidget)

        self.horizontalLayoutActions = QHBoxLayout()
        self.horizontalLayoutActions.setSpacing(8)
        self.horizontalLayoutActions.setObjectName(u"horizontalLayoutActions")
        self.horizontalLayoutActions.setContentsMargins(0, 0, 0, 0)
        self.horizontalSpacerActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayoutActions.addItem(self.horizontalSpacerActions)

        self.Tombol_Edit = QPushButton(self.tabTransaksi)
        self.Tombol_Edit.setObjectName(u"Tombol_Edit")

        self.horizontalLayoutActions.addWidget(self.Tombol_Edit)

        self.Tombol_Hapus = QPushButton(self.tabTransaksi)
        self.Tombol_Hapus.setObjectName(u"Tombol_Hapus")

        self.horizontalLayoutActions.addWidget(self.Tombol_Hapus)


        self.verticalLayoutTransaksi.addLayout(self.horizontalLayoutActions)

        self.tabWidget.addTab(self.tabTransaksi, "")
        self.tabBank = QWidget()
        self.tabBank.setObjectName(u"tabBank")
        self.verticalLayoutBank = QVBoxLayout(self.tabBank)
        self.verticalLayoutBank.setObjectName(u"verticalLayoutBank")
        self.Bank_gridLayoutForm = QGridLayout()
        self.Bank_gridLayoutForm.setObjectName(u"Bank_gridLayoutForm")
        self.Bank_gridLayoutForm.setHorizontalSpacing(10)
        self.Bank_gridLayoutForm.setVerticalSpacing(6)
        self.Bank_gridLayoutForm.setContentsMargins(0, 0, 0, 0)
        self.Bank_Input_Deskripsi = QLineEdit(self.tabBank)
        self.Bank_Input_Deskripsi.setObjectName(u"Bank_Input_Deskripsi")
        sizePolicy.setHeightForWidth(self.Bank_Input_Deskripsi.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Deskripsi.setSizePolicy(sizePolicy)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Deskripsi, 3, 4, 1, 1)

        self.Bank_Input_Transaksi = QLineEdit(self.tabBank)
        self.Bank_Input_Transaksi.setObjectName(u"Bank_Input_Transaksi")
        sizePolicy.setHeightForWidth(self.Bank_Input_Transaksi.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Transaksi.setSizePolicy(sizePolicy)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Transaksi, 3, 2, 1, 1)

        self.Bank_lblDeskripsi = QLabel(self.tabBank)
        self.Bank_lblDeskripsi.setObjectName(u"Bank_lblDeskripsi")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblDeskripsi, 3, 3, 1, 1)

        self.Bank_lblJenis = QLabel(self.tabBank)
        self.Bank_lblJenis.setObjectName(u"Bank_lblJenis")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblJenis, 0, 3, 1, 1)

        self.Bank_Input_Jenis = QComboBox(self.tabBank)
        self.Bank_Input_Jenis.addItem("")
        self.Bank_Input_Jenis.addItem("")
        self.Bank_Input_Jenis.setObjectName(u"Bank_Input_Jenis")
        sizePolicy.setHeightForWidth(self.Bank_Input_Jenis.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Jenis.setSizePolicy(sizePolicy)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Jenis, 0, 4, 1, 1)

        self.Bank_lblDari = QLabel(self.tabBank)
        self.Bank_lblDari.setObjectName(u"Bank_lblDari")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblDari, 1, 0, 1, 1)

        self.Bank_lblKe = QLabel(self.tabBank)
        self.Bank_lblKe.setObjectName(u"Bank_lblKe")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblKe, 1, 3, 1, 1)

        self.Bank_lblTanggal = QLabel(self.tabBank)
        self.Bank_lblTanggal.setObjectName(u"Bank_lblTanggal")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblTanggal, 0, 0, 1, 1)

        self.Bank_Input_Tanggal = QDateEdit(self.tabBank)
        self.Bank_Input_Tanggal.setObjectName(u"Bank_Input_Tanggal")
        sizePolicy.setHeightForWidth(self.Bank_Input_Tanggal.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Tanggal.setSizePolicy(sizePolicy)
        self.Bank_Input_Tanggal.setCalendarPopup(True)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Tanggal, 0, 2, 1, 1)

        self.Bank_Input_Jumlah = QDoubleSpinBox(self.tabBank)
        self.Bank_Input_Jumlah.setObjectName(u"Bank_Input_Jumlah")
        sizePolicy.setHeightForWidth(self.Bank_Input_Jumlah.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Jumlah.setSizePolicy(sizePolicy)
        self.Bank_Input_Jumlah.setDecimals(2)
        self.Bank_Input_Jumlah.setMaximum(1000000000000.000000000000000)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Jumlah, 2, 4, 1, 1)

        self.Bank_lblTransaksi = QLabel(self.tabBank)
        self.Bank_lblTransaksi.setObjectName(u"Bank_lblTransaksi")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblTransaksi, 3, 0, 1, 1)

        self.Bank_lblKategori = QLabel(self.tabBank)
        self.Bank_lblKategori.setObjectName(u"Bank_lblKategori")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblKategori, 2, 0, 1, 1)

        self.Bank_Input_Kategori = QComboBox(self.tabBank)
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.addItem("")
        self.Bank_Input_Kategori.setObjectName(u"Bank_Input_Kategori")
        sizePolicy.setHeightForWidth(self.Bank_Input_Kategori.sizePolicy().hasHeightForWidth())
        self.Bank_Input_Kategori.setSizePolicy(sizePolicy)

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Kategori, 2, 2, 1, 1)

        self.Bank_lblJumlah = QLabel(self.tabBank)
        self.Bank_lblJumlah.setObjectName(u"Bank_lblJumlah")

        self.Bank_gridLayoutForm.addWidget(self.Bank_lblJumlah, 2, 3, 1, 1)

        self.Bank_Tombol_Tambah = QPushButton(self.tabBank)
        self.Bank_Tombol_Tambah.setObjectName(u"Bank_Tombol_Tambah")
        self.Bank_Tombol_Tambah.setMinimumSize(QSize(110, 70))
        self.Bank_Tombol_Tambah.setMaximumSize(QSize(110, 23))

        self.Bank_gridLayoutForm.addWidget(self.Bank_Tombol_Tambah, 0, 5, 3, 1, Qt.AlignVCenter)

        self.Bank_Input_Dari = QLineEdit(self.tabBank)
        self.Bank_Input_Dari.setObjectName(u"Bank_Input_Dari")

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Dari, 1, 2, 1, 1)

        self.Bank_Input_Dari_2 = QLineEdit(self.tabBank)
        self.Bank_Input_Dari_2.setObjectName(u"Bank_Input_Dari_2")

        self.Bank_gridLayoutForm.addWidget(self.Bank_Input_Dari_2, 1, 4, 1, 1)


        self.verticalLayoutBank.addLayout(self.Bank_gridLayoutForm)

        self.Bank_horizontalLayoutFilter = QHBoxLayout()
        self.Bank_horizontalLayoutFilter.setSpacing(8)
        self.Bank_horizontalLayoutFilter.setObjectName(u"Bank_horizontalLayoutFilter")
        self.Bank_lblBulan = QLabel(self.tabBank)
        self.Bank_lblBulan.setObjectName(u"Bank_lblBulan")

        self.Bank_horizontalLayoutFilter.addWidget(self.Bank_lblBulan)

        self.Bank_Filter_Bulan = QComboBox(self.tabBank)
        self.Bank_Filter_Bulan.setObjectName(u"Bank_Filter_Bulan")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.Bank_Filter_Bulan.sizePolicy().hasHeightForWidth())
        self.Bank_Filter_Bulan.setSizePolicy(sizePolicy1)
        self.Bank_Filter_Bulan.setMinimumSize(QSize(85, 0))

        self.Bank_horizontalLayoutFilter.addWidget(self.Bank_Filter_Bulan)

        self.Bank_lblFilterJenis = QLabel(self.tabBank)
        self.Bank_lblFilterJenis.setObjectName(u"Bank_lblFilterJenis")

        self.Bank_horizontalLayoutFilter.addWidget(self.Bank_lblFilterJenis)

        self.Bank_Filter_Jenis = QComboBox(self.tabBank)
        self.Bank_Filter_Jenis.addItem("")
        self.Bank_Filter_Jenis.addItem("")
        self.Bank_Filter_Jenis.setObjectName(u"Bank_Filter_Jenis")
        self.Bank_Filter_Jenis.setMinimumSize(QSize(110, 0))

        self.Bank_horizontalLayoutFilter.addWidget(self.Bank_Filter_Jenis)

        self.Bank_horizontalSpacerFilter = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Bank_horizontalLayoutFilter.addItem(self.Bank_horizontalSpacerFilter)

        self.Bank_Tombol_Refresh = QPushButton(self.tabBank)
        self.Bank_Tombol_Refresh.setObjectName(u"Bank_Tombol_Refresh")
        self.Bank_Tombol_Refresh.setMinimumSize(QSize(110, 0))

        self.Bank_horizontalLayoutFilter.addWidget(self.Bank_Tombol_Refresh)


        self.verticalLayoutBank.addLayout(self.Bank_horizontalLayoutFilter)

        self.Bank_tableWidget = QTableWidget(self.tabBank)
        if (self.Bank_tableWidget.columnCount() < 8):
            self.Bank_tableWidget.setColumnCount(8)
        __qtablewidgetitem6 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(0, __qtablewidgetitem6)
        __qtablewidgetitem7 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(1, __qtablewidgetitem7)
        __qtablewidgetitem8 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(2, __qtablewidgetitem8)
        __qtablewidgetitem9 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(3, __qtablewidgetitem9)
        __qtablewidgetitem10 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(4, __qtablewidgetitem10)
        __qtablewidgetitem11 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(5, __qtablewidgetitem11)
        __qtablewidgetitem12 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(6, __qtablewidgetitem12)
        __qtablewidgetitem13 = QTableWidgetItem()
        self.Bank_tableWidget.setHorizontalHeaderItem(7, __qtablewidgetitem13)
        self.Bank_tableWidget.setObjectName(u"Bank_tableWidget")
        self.Bank_tableWidget.setEditTriggers(QAbstractItemView.NoEditTriggers)
        self.Bank_tableWidget.setAlternatingRowColors(True)
        self.Bank_tableWidget.setSelectionBehavior(QAbstractItemView.SelectRows)
        self.Bank_tableWidget.setColumnCount(8)
        self.Bank_tableWidget.horizontalHeader().setDefaultSectionSize(94)

        self.verticalLayoutBank.addWidget(self.Bank_tableWidget)

        self.Bank_horizontalLayoutActions = QHBoxLayout()
        self.Bank_horizontalLayoutActions.setSpacing(8)
        self.Bank_horizontalLayoutActions.setObjectName(u"Bank_horizontalLayoutActions")
        self.Bank_horizontalSpacerActions = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.Bank_horizontalLayoutActions.addItem(self.Bank_horizontalSpacerActions)

        self.Bank_Tombol_Edit = QPushButton(self.tabBank)
        self.Bank_Tombol_Edit.setObjectName(u"Bank_Tombol_Edit")

        self.Bank_horizontalLayoutActions.addWidget(self.Bank_Tombol_Edit)

        self.Bank_Tombol_Hapus = QPushButton(self.tabBank)
        self.Bank_Tombol_Hapus.setObjectName(u"Bank_Tombol_Hapus")

        self.Bank_horizontalLayoutActions.addWidget(self.Bank_Tombol_Hapus)


        self.verticalLayoutBank.addLayout(self.Bank_horizontalLayoutActions)

        self.tabWidget.addTab(self.tabBank, "")

        self.verticalLayoutMain.addWidget(self.tabWidget)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 796, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        self.tabWidget.setCurrentIndex(0)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Finance Tracker", None))
        self.Input_Tipe.setItemText(0, QCoreApplication.translate("MainWindow", u"Pemasukan", None))
        self.Input_Tipe.setItemText(1, QCoreApplication.translate("MainWindow", u"Pengeluaran", None))

        self.Nama_Transaksi.setText(QCoreApplication.translate("MainWindow", u"Nama Transaksi:", None))
        self.Jumlah.setText(QCoreApplication.translate("MainWindow", u"Jumlah:", None))
        self.Tombol_Tambah.setText(QCoreApplication.translate("MainWindow", u"Tambah", None))
        self.Tipe.setText(QCoreApplication.translate("MainWindow", u"Tipe:", None))
        self.Deskripsi.setText(QCoreApplication.translate("MainWindow", u"Deskripsi           :", None))
        self.Tanggal.setText(QCoreApplication.translate("MainWindow", u"Tanggal            :", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Kategori:", None))
        self.Input_Kategori.setItemText(0, QCoreApplication.translate("MainWindow", u"Makanan & Minum", None))
        self.Input_Kategori.setItemText(1, QCoreApplication.translate("MainWindow", u"Transportasi", None))
        self.Input_Kategori.setItemText(2, QCoreApplication.translate("MainWindow", u"Belanja Harian", None))
        self.Input_Kategori.setItemText(3, QCoreApplication.translate("MainWindow", u"Tagihan (Listrik/Air)", None))
        self.Input_Kategori.setItemText(4, QCoreApplication.translate("MainWindow", u"Sewa/Kost", None))
        self.Input_Kategori.setItemText(5, QCoreApplication.translate("MainWindow", u"Kesehatan", None))
        self.Input_Kategori.setItemText(6, QCoreApplication.translate("MainWindow", u"Pendidikan", None))
        self.Input_Kategori.setItemText(7, QCoreApplication.translate("MainWindow", u"Hiburan", None))
        self.Input_Kategori.setItemText(8, QCoreApplication.translate("MainWindow", u"Pulsa & Internet", None))
        self.Input_Kategori.setItemText(9, QCoreApplication.translate("MainWindow", u"Perawatan (Skincare/Pangkas)", None))
        self.Input_Kategori.setItemText(10, QCoreApplication.translate("MainWindow", u"Donasi", None))
        self.Input_Kategori.setItemText(11, QCoreApplication.translate("MainWindow", u"Cicilan/Hutang", None))
        self.Input_Kategori.setItemText(12, QCoreApplication.translate("MainWindow", u"Gaji", None))
        self.Input_Kategori.setItemText(13, QCoreApplication.translate("MainWindow", u"Bonus/THR", None))
        self.Input_Kategori.setItemText(14, QCoreApplication.translate("MainWindow", u"Usaha/Freelance", None))
        self.Input_Kategori.setItemText(15, QCoreApplication.translate("MainWindow", u"Lainnya", None))

        self.Bulan.setText(QCoreApplication.translate("MainWindow", u"Bulan:", None))
        self.Tipe_2.setText(QCoreApplication.translate("MainWindow", u"Tipe:", None))
        self.Input_Tipe_2.setItemText(0, QCoreApplication.translate("MainWindow", u"Pemasukan", None))
        self.Input_Tipe_2.setItemText(1, QCoreApplication.translate("MainWindow", u"Pengeluaran", None))

        self.Tombol_Refresh.setText(QCoreApplication.translate("MainWindow", u"Refresh", None))
        ___qtablewidgetitem = self.tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"Tanggal", None));
        ___qtablewidgetitem1 = self.tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Tipe", None));
        ___qtablewidgetitem2 = self.tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Kategori", None));
        ___qtablewidgetitem3 = self.tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Nama Transaksi", None));
        ___qtablewidgetitem4 = self.tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("MainWindow", u"Deskripsi", None));
        ___qtablewidgetitem5 = self.tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("MainWindow", u"Jumlah", None));
        self.Tombol_Edit.setText(QCoreApplication.translate("MainWindow", u"Edit Terpilih", None))
        self.Tombol_Hapus.setText(QCoreApplication.translate("MainWindow", u"Hapus Terpilih", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabTransaksi), QCoreApplication.translate("MainWindow", u"Transaksi", None))
        self.Bank_lblDeskripsi.setText(QCoreApplication.translate("MainWindow", u"Deskripsi:", None))
        self.Bank_lblJenis.setText(QCoreApplication.translate("MainWindow", u"Jenis:", None))
        self.Bank_Input_Jenis.setItemText(0, QCoreApplication.translate("MainWindow", u"Pemasukan", None))
        self.Bank_Input_Jenis.setItemText(1, QCoreApplication.translate("MainWindow", u"Pengeluaran", None))

        self.Bank_lblDari.setText(QCoreApplication.translate("MainWindow", u"Dari:", None))
        self.Bank_lblKe.setText(QCoreApplication.translate("MainWindow", u"Ke:", None))
        self.Bank_lblTanggal.setText(QCoreApplication.translate("MainWindow", u"Tanggal:", None))
        self.Bank_lblTransaksi.setText(QCoreApplication.translate("MainWindow", u"Transaksi:", None))
        self.Bank_lblKategori.setText(QCoreApplication.translate("MainWindow", u"Kategori:", None))
        self.Bank_Input_Kategori.setItemText(0, QCoreApplication.translate("MainWindow", u"Transfer", None))
        self.Bank_Input_Kategori.setItemText(1, QCoreApplication.translate("MainWindow", u"Tarik Tunai", None))
        self.Bank_Input_Kategori.setItemText(2, QCoreApplication.translate("MainWindow", u"Top Up E-Wallet", None))
        self.Bank_Input_Kategori.setItemText(3, QCoreApplication.translate("MainWindow", u"Belanja Online", None))
        self.Bank_Input_Kategori.setItemText(4, QCoreApplication.translate("MainWindow", u"Setor Tunai", None))
        self.Bank_Input_Kategori.setItemText(5, QCoreApplication.translate("MainWindow", u"Pajak", None))
        self.Bank_Input_Kategori.setItemText(6, QCoreApplication.translate("MainWindow", u"Lainnya", None))

        self.Bank_lblJumlah.setText(QCoreApplication.translate("MainWindow", u"Jumlah:", None))
        self.Bank_Tombol_Tambah.setText(QCoreApplication.translate("MainWindow", u"Tambah", None))
        self.Bank_lblBulan.setText(QCoreApplication.translate("MainWindow", u"Bulan:", None))
        self.Bank_lblFilterJenis.setText(QCoreApplication.translate("MainWindow", u"Jenis:", None))
        self.Bank_Filter_Jenis.setItemText(0, QCoreApplication.translate("MainWindow", u"Pemasukan", None))
        self.Bank_Filter_Jenis.setItemText(1, QCoreApplication.translate("MainWindow", u"Pengeluaran", None))

        self.Bank_Tombol_Refresh.setText(QCoreApplication.translate("MainWindow", u"Refresh", None))
        ___qtablewidgetitem6 = self.Bank_tableWidget.horizontalHeaderItem(0)
        ___qtablewidgetitem6.setText(QCoreApplication.translate("MainWindow", u"Tanggal", None));
        ___qtablewidgetitem7 = self.Bank_tableWidget.horizontalHeaderItem(1)
        ___qtablewidgetitem7.setText(QCoreApplication.translate("MainWindow", u"Jenis", None));
        ___qtablewidgetitem8 = self.Bank_tableWidget.horizontalHeaderItem(2)
        ___qtablewidgetitem8.setText(QCoreApplication.translate("MainWindow", u"Dari", None));
        ___qtablewidgetitem9 = self.Bank_tableWidget.horizontalHeaderItem(3)
        ___qtablewidgetitem9.setText(QCoreApplication.translate("MainWindow", u"Ke", None));
        ___qtablewidgetitem10 = self.Bank_tableWidget.horizontalHeaderItem(4)
        ___qtablewidgetitem10.setText(QCoreApplication.translate("MainWindow", u"Kategori", None));
        ___qtablewidgetitem11 = self.Bank_tableWidget.horizontalHeaderItem(5)
        ___qtablewidgetitem11.setText(QCoreApplication.translate("MainWindow", u"Transaksi", None));
        ___qtablewidgetitem12 = self.Bank_tableWidget.horizontalHeaderItem(6)
        ___qtablewidgetitem12.setText(QCoreApplication.translate("MainWindow", u"Deskripsi", None));
        ___qtablewidgetitem13 = self.Bank_tableWidget.horizontalHeaderItem(7)
        ___qtablewidgetitem13.setText(QCoreApplication.translate("MainWindow", u"Jumlah", None));
        self.Bank_Tombol_Edit.setText(QCoreApplication.translate("MainWindow", u"Edit Terpilih", None))
        self.Bank_Tombol_Hapus.setText(QCoreApplication.translate("MainWindow", u"Hapus Terpilih", None))
        self.tabWidget.setTabText(self.tabWidget.indexOf(self.tabBank), QCoreApplication.translate("MainWindow", u"Bank", None))
    # retranslateUi

