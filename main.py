import sys
import sqlite3
import os
from datetime import datetime

from PySide6.QtCore import Qt, QDate
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableWidgetItem,
    QDialog,
    QVBoxLayout,
    QFormLayout,
    QDateEdit,
    QComboBox,
    QLineEdit,
    QDoubleSpinBox,
    QPushButton,
    QHBoxLayout,
    QHeaderView,
    QLabel,
)

from interface import Ui_MainWindow


# ===================== DB (SQLite) =====================
class FinanceDB:
    def __init__(self, db_path="finance.db"):
        self.db_path = db_path
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        with self._connect() as db:
            # ----- TAB TRANSAKSI -----
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS transaksi (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tanggal TEXT NOT NULL,         -- YYYY-MM-DD
                    tipe TEXT NOT NULL,            -- INCOME / EXPENSE
                    transaksi TEXT NOT NULL,       -- Nama Transaksi
                    deskripsi TEXT,
                    jumlah REAL NOT NULL,
                    dibuat_pada TEXT NOT NULL
                );
                """
            )
            db.execute("CREATE INDEX IF NOT EXISTS idx_tanggal ON transaksi(tanggal);")
            db.execute("CREATE INDEX IF NOT EXISTS idx_tipe ON transaksi(tipe);")

            cols = [r[1] for r in db.execute("PRAGMA table_info(transaksi);").fetchall()]
            if "kategori" not in cols:
                db.execute("ALTER TABLE transaksi ADD COLUMN kategori TEXT;")
                db.execute("CREATE INDEX IF NOT EXISTS idx_kategori ON transaksi(kategori);")

            # ----- TAB BANK -----
            db.execute(
                """
                CREATE TABLE IF NOT EXISTS bank_transaksi (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    tanggal TEXT NOT NULL,         -- YYYY-MM-DD
                    jenis TEXT NOT NULL,           -- INCOME / EXPENSE
                    dari TEXT NOT NULL,
                    ke TEXT NOT NULL,
                    kategori TEXT,
                    transaksi TEXT NOT NULL,
                    deskripsi TEXT,
                    jumlah REAL NOT NULL,
                    dibuat_pada TEXT NOT NULL
                );
                """
            )
            db.execute("CREATE INDEX IF NOT EXISTS idx_bank_tanggal ON bank_transaksi(tanggal);")
            db.execute("CREATE INDEX IF NOT EXISTS idx_bank_jenis ON bank_transaksi(jenis);")
            db.execute("CREATE INDEX IF NOT EXISTS idx_bank_kategori ON bank_transaksi(kategori);")

    # ===== CRUD TRANSAKSI =====
    def add(self, tanggal, tipe, kategori, transaksi, deskripsi, jumlah):
        with self._connect() as db:
            db.execute(
                """
                INSERT INTO transaksi(tanggal, tipe, kategori, transaksi, deskripsi, jumlah, dibuat_pada)
                VALUES(?,?,?,?,?,?,?)
                """,
                (
                    tanggal,
                    tipe,
                    kategori,
                    transaksi,
                    deskripsi,
                    float(jumlah),
                    datetime.now().isoformat(timespec="seconds"),
                ),
            )

    def update(self, trx_id, tanggal, tipe, kategori, transaksi, deskripsi, jumlah):
        with self._connect() as db:
            db.execute(
                """
                UPDATE transaksi
                SET tanggal=?, tipe=?, kategori=?, transaksi=?, deskripsi=?, jumlah=?
                WHERE id=?
                """,
                (tanggal, tipe, kategori, transaksi, deskripsi, float(jumlah), int(trx_id)),
            )

    def delete(self, trx_id):
        with self._connect() as db:
            db.execute("DELETE FROM transaksi WHERE id=?", (int(trx_id),))

    def list(self, month=None, tipe=None):
        q = "SELECT id, tanggal, tipe, kategori, transaksi, deskripsi, jumlah FROM transaksi"
        where, params = [], []

        if month and month != "ALL":
            where.append("substr(tanggal,1,7)=?")
            params.append(month)

        if tipe and tipe != "ALL":
            where.append("tipe=?")
            params.append(tipe)

        if where:
            q += " WHERE " + " AND ".join(where)

        q += " ORDER BY tanggal DESC, id DESC"

        with self._connect() as db:
            return db.execute(q, params).fetchall()

    def months(self):
        with self._connect() as db:
            rows = db.execute(
                "SELECT DISTINCT substr(tanggal,1,7) ym FROM transaksi ORDER BY ym DESC"
            ).fetchall()
            return [r[0] for r in rows]

    # ===== RINGKASAN / LAPORAN TRANSAKSI =====
    def summary(self, month=None):
        where = ""
        params = []
        if month and month != "ALL":
            where = "WHERE substr(tanggal,1,7)=?"
            params.append(month)

        q = f"""
            SELECT
                COALESCE(SUM(CASE WHEN tipe='INCOME' THEN jumlah END), 0) AS total_income,
                COALESCE(SUM(CASE WHEN tipe='EXPENSE' THEN jumlah END), 0) AS total_expense,
                COUNT(*) AS total_trx
            FROM transaksi
            {where}
        """

        with self._connect() as db:
            income, expense, total_trx = db.execute(q, params).fetchone()
            saldo = float(income) - float(expense)
            return float(income), float(expense), float(saldo), int(total_trx)

    # ===== CRUD BANK =====
    def bank_add(self, tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah):
        with self._connect() as db:
            db.execute(
                """
                INSERT INTO bank_transaksi(tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah, dibuat_pada)
                VALUES(?,?,?,?,?,?,?,?,?)
                """,
                (
                    tanggal,
                    jenis,
                    dari,
                    ke,
                    kategori,
                    transaksi,
                    deskripsi,
                    float(jumlah),
                    datetime.now().isoformat(timespec="seconds"),
                ),
            )

    def bank_update(self, bank_id, tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah):
        with self._connect() as db:
            db.execute(
                """
                UPDATE bank_transaksi
                SET tanggal=?, jenis=?, dari=?, ke=?, kategori=?, transaksi=?, deskripsi=?, jumlah=?
                WHERE id=?
                """,
                (
                    tanggal,
                    jenis,
                    dari,
                    ke,
                    kategori,
                    transaksi,
                    deskripsi,
                    float(jumlah),
                    int(bank_id),
                ),
            )

    def bank_delete(self, bank_id):
        with self._connect() as db:
            db.execute("DELETE FROM bank_transaksi WHERE id=?", (int(bank_id),))

    def bank_list(self, month=None, jenis=None):
        q = "SELECT id, tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah FROM bank_transaksi"
        where, params = [], []

        if month and month != "ALL":
            where.append("substr(tanggal,1,7)=?")
            params.append(month)

        if jenis and jenis != "ALL":
            where.append("jenis=?")
            params.append(jenis)

        if where:
            q += " WHERE " + " AND ".join(where)

        q += " ORDER BY tanggal DESC, id DESC"

        with self._connect() as db:
            return db.execute(q, params).fetchall()

    def bank_months(self):
        with self._connect() as db:
            rows = db.execute(
                "SELECT DISTINCT substr(tanggal,1,7) ym FROM bank_transaksi ORDER BY ym DESC"
            ).fetchall()
            return [r[0] for r in rows]


    # ===== RINGKASAN / LAPORAN BANK =====
    def bank_summary(self, month=None, jenis=None):
        where_parts = []
        params = []

        if month and month != "ALL":
            where_parts.append("substr(tanggal,1,7)=?")
            params.append(month)

        if jenis and jenis != "ALL":
            where_parts.append("jenis=?")
            params.append(jenis)

        where = ("WHERE " + " AND ".join(where_parts)) if where_parts else ""

        q = (
            "SELECT "
            "COALESCE(SUM(CASE WHEN jenis='INCOME' THEN jumlah END), 0) AS total_income, "
            "COALESCE(SUM(CASE WHEN jenis='EXPENSE' THEN jumlah END), 0) AS total_expense, "
            "COUNT(*) AS total_trx "
            "FROM bank_transaksi " + where
        )

        with self._connect() as db:
            income, expense, total_trx = db.execute(q, params).fetchone()
            saldo = float(income) - float(expense)
            return float(income), float(expense), float(saldo), int(total_trx)


# ===================== Dialog Edit (Transaksi) =====================
class EditDialog(QDialog):
    def __init__(
        self,
        parent,
        *,
        trx_id,
        tanggal,
        tipe,
        kategori,
        transaksi,
        deskripsi,
        jumlah,
        kategori_list,
    ):
        super().__init__(parent)
        self.setWindowTitle("Edit Transaksi")
        self.trx_id = trx_id

        lay = QVBoxLayout(self)
        form = QFormLayout()
        lay.addLayout(form)

        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        y, m, d = map(int, tanggal.split("-"))
        self.date_edit.setDate(QDate(y, m, d))
        form.addRow("Tanggal", self.date_edit)

        self.type_combo = QComboBox()
        self.type_combo.addItem("Pemasukan", "INCOME")
        self.type_combo.addItem("Pengeluaran", "EXPENSE")
        self.type_combo.setCurrentIndex(0 if tipe == "INCOME" else 1)
        form.addRow("Tipe", self.type_combo)

        # Kategori (ambil list dari UI utama)
        self.kat_combo = QComboBox()
        for k in kategori_list:
            self.kat_combo.addItem(k, k)

        idx_kat = self.kat_combo.findText(kategori or "", Qt.MatchFixedString)
        if idx_kat >= 0:
            self.kat_combo.setCurrentIndex(idx_kat)
        else:
            # kalau kategori lama tidak ada di list, tetap tampilkan
            if (kategori or "").strip():
                self.kat_combo.insertItem(0, kategori, kategori)
                self.kat_combo.setCurrentIndex(0)
        form.addRow("Kategori", self.kat_combo)

        self.trx_edit = QLineEdit(transaksi)
        form.addRow("Transaksi", self.trx_edit)

        self.desc_edit = QLineEdit(deskripsi or "")
        form.addRow("Deskripsi", self.desc_edit)

        self.jumlah_spin = QDoubleSpinBox()
        self.jumlah_spin.setMaximum(10**12)
        self.jumlah_spin.setDecimals(2)
        self.jumlah_spin.setValue(float(jumlah))
        form.addRow("Jumlah", self.jumlah_spin)

        row_btn = QHBoxLayout()
        lay.addLayout(row_btn)
        row_btn.addStretch(1)

        btn_cancel = QPushButton("Batal")
        btn_save = QPushButton("Simpan")
        btn_save.setDefault(True)

        row_btn.addWidget(btn_cancel)
        row_btn.addWidget(btn_save)

        btn_cancel.clicked.connect(self.reject)
        btn_save.clicked.connect(self.accept)
        self.setMinimumWidth(520)
        
    def values(self):
        return (
            self.trx_id,
            self.date_edit.date().toString("yyyy-MM-dd"),
            self.type_combo.currentData(),
            self.kat_combo.currentText().strip(),
            self.trx_edit.text().strip(),
            self.desc_edit.text().strip(),
            float(self.jumlah_spin.value()),
        )


# ===================== Dialog Edit (Bank) =====================
class BankEditDialog(QDialog):
    def __init__(
        self,
        parent,
        *,
        bank_id,
        tanggal,
        jenis,
        dari,
        ke,
        kategori,
        transaksi,
        deskripsi,
        jumlah,
        kategori_list,
    ):
        super().__init__(parent)
        self.setWindowTitle("Edit Transaksi Bank")
        self.bank_id = bank_id

        lay = QVBoxLayout(self)
        form = QFormLayout()
        lay.addLayout(form)

        self.date_edit = QDateEdit()
        self.date_edit.setCalendarPopup(True)
        y, m, d = map(int, tanggal.split("-"))
        self.date_edit.setDate(QDate(y, m, d))
        form.addRow("Tanggal", self.date_edit)

        self.jenis_combo = QComboBox()
        self.jenis_combo.addItem("Pemasukan", "INCOME")
        self.jenis_combo.addItem("Pengeluaran", "EXPENSE")
        self.jenis_combo.setCurrentIndex(0 if jenis == "INCOME" else 1)
        form.addRow("Jenis", self.jenis_combo)

        self.dari_edit = QLineEdit(dari or "")
        form.addRow("Dari", self.dari_edit)

        self.ke_edit = QLineEdit(ke or "")
        form.addRow("Ke", self.ke_edit)

        self.kat_combo = QComboBox()
        for k in kategori_list:
            self.kat_combo.addItem(k, k)

        idx_kat = self.kat_combo.findText(kategori or "", Qt.MatchFixedString)
        if idx_kat >= 0:
            self.kat_combo.setCurrentIndex(idx_kat)
        else:
            if (kategori or "").strip():
                self.kat_combo.insertItem(0, kategori, kategori)
                self.kat_combo.setCurrentIndex(0)
        form.addRow("Kategori", self.kat_combo)

        self.trx_edit = QLineEdit(transaksi or "")
        form.addRow("Transaksi", self.trx_edit)

        self.desc_edit = QLineEdit(deskripsi or "")
        form.addRow("Deskripsi", self.desc_edit)

        self.jumlah_spin = QDoubleSpinBox()
        self.jumlah_spin.setMaximum(10**12)
        self.jumlah_spin.setDecimals(2)
        self.jumlah_spin.setValue(float(jumlah))
        form.addRow("Jumlah", self.jumlah_spin)

        row_btn = QHBoxLayout()
        lay.addLayout(row_btn)
        row_btn.addStretch(1)

        btn_cancel = QPushButton("Batal")
        btn_save = QPushButton("Simpan")
        btn_save.setDefault(True)

        row_btn.addWidget(btn_cancel)
        row_btn.addWidget(btn_save)

        btn_cancel.clicked.connect(self.reject)
        btn_save.clicked.connect(self.accept)
        self.setMinimumWidth(520)

    def values(self):
        return (
            self.bank_id,
            self.date_edit.date().toString("yyyy-MM-dd"),
            self.jenis_combo.currentData(),
            self.dari_edit.text().strip(),
            self.ke_edit.text().strip(),
            self.kat_combo.currentText().strip(),
            self.trx_edit.text().strip(),
            self.desc_edit.text().strip(),
            float(self.jumlah_spin.value()),
        )


# ===================== Helpers =====================
def rupiah(n: float) -> str:
    s = f"{n:,.2f}"
    s = s.replace(",", "X").replace(".", ",").replace("X", ".")
    return "Rp " + s


def map_type_ui_to_db(text: str) -> str:
    return "INCOME" if text.strip().lower().startswith("pemas") else "EXPENSE"


def map_type_db_to_ui(code: str) -> str:
    return "Pemasukan" if code == "INCOME" else "Pengeluaran"

def load_qss(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        return f.read()



# ===================== Main App =====================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Label ringkasan di statusbar
        self.lbl_summary_trx = QLabel()
        self.lbl_summary_bank = QLabel()
        self.statusBar().addPermanentWidget(self.lbl_summary_trx)
        self.statusBar().addPermanentWidget(self.lbl_summary_bank)
        self.lbl_summary_bank.hide()

        self.db = FinanceDB("finance.db")

        # ===================== TAB TRANSAKSI =====================
        tbl = self.ui.tableWidget
        tbl.setColumnCount(6)
        tbl.setHorizontalHeaderLabels(
            ["Tanggal", "Tipe", "Kategori", "Nama Transaksi", "Deskripsi", "Jumlah"]
        )
        hdr = tbl.horizontalHeader()
        hdr.setSectionResizeMode(QHeaderView.Stretch)
        hdr.setStretchLastSection(True)
        tbl.verticalHeader().setVisible(False)

        self.ui.Input_Tanggal.setCalendarPopup(True)
        self.ui.Input_Tanggal.setDate(QDate.currentDate())

        # Filter tipe_2 jadi ada "Semua Tipe"
        self.ui.Input_Tipe_2.blockSignals(True)
        self.ui.Input_Tipe_2.clear()
        self.ui.Input_Tipe_2.addItem("Semua Tipe", "ALL")
        self.ui.Input_Tipe_2.addItem("Pemasukan", "INCOME")
        self.ui.Input_Tipe_2.addItem("Pengeluaran", "EXPENSE")
        self.ui.Input_Tipe_2.setCurrentIndex(0)
        self.ui.Input_Tipe_2.blockSignals(False)

        # Connect tombol transaksi
        self.ui.Tombol_Tambah.clicked.connect(self.on_add)
        self.ui.Tombol_Refresh.clicked.connect(self.refresh_table)
        self.ui.Tombol_Edit.clicked.connect(self.on_edit)
        self.ui.Tombol_Hapus.clicked.connect(self.on_delete)

        # Filter changes transaksi
        self.ui.Input_Bulan.currentIndexChanged.connect(self.refresh_table)
        self.ui.Input_Tipe_2.currentIndexChanged.connect(self.refresh_table)

        self.reload_months()
        self.refresh_table()       

        # ===================== TAB BANK =====================
        self._setup_bank_tab()

        # Statusbar ringkasan ikut tab aktif
        self._init_summary_switch()

    # --------- helpers umum ----------
    def _trx_widget(self) -> QLineEdit:
        # handle typo Input_Transaksi vs Inpus_Transaksi
        w = getattr(self.ui, "Input_Transaksi", None)
        if w is None:
            w = getattr(self.ui, "Inpus_Transaksi", None)
        return w

    def _kategori_list(self):
        cb = self.ui.Input_Kategori
        return [cb.itemText(i) for i in range(cb.count())]

    # --------- transaksi tab ----------
    def reload_months(self):
        current = self.ui.Input_Bulan.currentData()

        self.ui.Input_Bulan.blockSignals(True)
        self.ui.Input_Bulan.clear()
        self.ui.Input_Bulan.addItem("Semua Bulan", "ALL")
        for ym in self.db.months():
            self.ui.Input_Bulan.addItem(ym, ym)

        idx = self.ui.Input_Bulan.findData(current)
        self.ui.Input_Bulan.setCurrentIndex(idx if idx >= 0 else 0)
        self.ui.Input_Bulan.blockSignals(False)

    def on_add(self):
        tanggal = self.ui.Input_Tanggal.date().toString("yyyy-MM-dd")
        tipe = map_type_ui_to_db(self.ui.Input_Tipe.currentText())
        kategori = self.ui.Input_Kategori.currentText().strip()

        trx_w = self._trx_widget()
        if trx_w is None:
            QMessageBox.critical(
                self,
                "Error UI",
                "Widget input transaksi tidak ditemukan (Input_Transaksi / Inpus_Transaksi).",
            )
            return

        transaksi = trx_w.text().strip()
        deskripsi = self.ui.Input_Deskripsi.text().strip()
        jumlah = float(self.ui.Input_Jumlah.value())

        if not transaksi:
            QMessageBox.warning(self, "Validasi", "Transaksi wajib diisi.")
            return
        if jumlah <= 0:
            QMessageBox.warning(self, "Validasi", "Jumlah harus lebih dari 0.")
            return

        self.db.add(tanggal, tipe, kategori, transaksi, deskripsi, jumlah)

        trx_w.clear()
        self.ui.Input_Deskripsi.clear()
        self.ui.Input_Jumlah.setValue(0.0)

        self.reload_months()
        self.refresh_table()

    def refresh_table(self):
        month = self.ui.Input_Bulan.currentData() or "ALL"
        tipe_filter = self.ui.Input_Tipe_2.currentData() or "ALL"

        rows = self.db.list(month=month, tipe=tipe_filter)

        tbl = self.ui.tableWidget
        tbl.setRowCount(0)

        for trx_id, tanggal, tipe, kategori, transaksi, deskripsi, jumlah in rows:
            r = tbl.rowCount()
            tbl.insertRow(r)

            it_tgl = QTableWidgetItem(tanggal)
            it_tgl.setData(Qt.UserRole, int(trx_id))
            tbl.setItem(r, 0, it_tgl)

            tbl.setItem(r, 1, QTableWidgetItem(map_type_db_to_ui(tipe)))
            tbl.setItem(r, 2, QTableWidgetItem(kategori or ""))
            tbl.setItem(r, 3, QTableWidgetItem(transaksi))
            tbl.setItem(r, 4, QTableWidgetItem(deskripsi or ""))

            it_jml = QTableWidgetItem(rupiah(float(jumlah)))
            it_jml.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            it_jml.setData(Qt.UserRole, float(jumlah))
            tbl.setItem(r, 5, it_jml)

        self.refresh_summary()

    def refresh_summary(self):
        month = self.ui.Input_Bulan.currentData() or "ALL"
        income, expense, saldo, total_trx = self.db.summary(month=month)

        self.lbl_summary_trx.setText(
            f"Pemasukan: {rupiah(income)} | "
            f"Pengeluaran: {rupiah(expense)} | "
            f"Saldo: {rupiah(saldo)} | "
            f"Transaksi: {total_trx}"
        )

    def refresh_bank_summary(self):
        """Ringkasan khusus tab Bank (mengikuti filter bulan & jenis di tab Bank)."""
        if not hasattr(self.ui, "Bank_Filter_Bulan") or not hasattr(self.ui, "Bank_Filter_Jenis"):
            return

        month = self.ui.Bank_Filter_Bulan.currentData() or "ALL"
        jenis_filter = self.ui.Bank_Filter_Jenis.currentData() or "ALL"
        income, expense, saldo, total_trx = self.db.bank_summary(month=month, jenis=jenis_filter)

        self.lbl_summary_bank.setText(
            f"Bank - Pemasukan: {rupiah(income)} | "
            f"Pengeluaran: {rupiah(expense)} | "
            f"Saldo: {rupiah(saldo)} | "
            f"Transaksi: {total_trx}"
        )

    def _get_tab_widget(self):
        """Ambil QTabWidget dari UI dengan beberapa kemungkinan nama objek."""
        for name in ("tabWidget", "TabWidget", "tab_widget", "tabs", "Tab", "tabWidget_2"):
            w = getattr(self.ui, name, None)
            if w is not None:
                return w
        return None

    def _init_summary_switch(self):
        """Biar ringkasan statusbar ikut tab aktif (Transaksi vs Bank)."""
        self._tab_widget = self._get_tab_widget()
        self._bank_tab_index = None

        if self._tab_widget is None:
            self.lbl_summary_trx.show()
            self.lbl_summary_bank.hide()
            return

        # Deteksi index tab Bank dari teks tab (lebih aman daripada asumsi index=1)
        try:
            for i in range(self._tab_widget.count()):
                if "bank" in self._tab_widget.tabText(i).lower():
                    self._bank_tab_index = i
                    break
        except Exception:
            self._bank_tab_index = None

        # Fallback: kalau tidak ketemu tapi tab >= 2, anggap tab ke-2 itu Bank
        if self._bank_tab_index is None and getattr(self._tab_widget, "count", lambda: 0)() >= 2:
            self._bank_tab_index = 1

        self._tab_widget.currentChanged.connect(self._on_tab_changed)
        self._on_tab_changed(self._tab_widget.currentIndex())

    def _on_tab_changed(self, idx: int):
        is_bank = self._bank_tab_index is not None and idx == self._bank_tab_index
        self.lbl_summary_bank.setVisible(is_bank)
        self.lbl_summary_trx.setVisible(not is_bank)

        # Pastikan angka ringkasan ikut data tab yang sedang dibuka
        if is_bank:
            self.refresh_bank_summary()
        else:
            self.refresh_summary()

    def _selected_id(self):
        sel = self.ui.tableWidget.selectionModel().selectedRows()
        if not sel:
            return None
        row = sel[0].row()
        it = self.ui.tableWidget.item(row, 0)
        return int(it.data(Qt.UserRole))

    def on_edit(self):
        trx_id = self._selected_id()
        if trx_id is None:
            QMessageBox.information(self, "Info", "Pilih satu transaksi dulu.")
            return

        row = self.ui.tableWidget.selectionModel().selectedRows()[0].row()

        tanggal = self.ui.tableWidget.item(row, 0).text()
        tipe = map_type_ui_to_db(self.ui.tableWidget.item(row, 1).text())
        kategori = self.ui.tableWidget.item(row, 2).text()
        transaksi = self.ui.tableWidget.item(row, 3).text()
        deskripsi = self.ui.tableWidget.item(row, 4).text()
        jumlah = float(self.ui.tableWidget.item(row, 5).data(Qt.UserRole) or 0.0)

        dlg = EditDialog(
            self,
            trx_id=trx_id,
            tanggal=tanggal,
            tipe=tipe,
            kategori=kategori,
            transaksi=transaksi,
            deskripsi=deskripsi,
            jumlah=jumlah,
            kategori_list=self._kategori_list(),
        )

        if dlg.exec() == QDialog.Accepted:
            trx_id, tanggal, tipe, kategori, transaksi, deskripsi, jumlah = dlg.values()

            if not transaksi:
                QMessageBox.warning(self, "Validasi", "Transaksi wajib diisi.")
                return
            if jumlah <= 0:
                QMessageBox.warning(self, "Validasi", "Jumlah harus lebih dari 0.")
                return

            self.db.update(trx_id, tanggal, tipe, kategori, transaksi, deskripsi, jumlah)
            self.reload_months()
            self.refresh_table()

    def on_delete(self):
        trx_id = self._selected_id()
        if trx_id is None:
            QMessageBox.information(self, "Info", "Pilih satu transaksi dulu.")
            return

        res = QMessageBox.question(self, "Konfirmasi", "Hapus transaksi ini?")
        if res == QMessageBox.Yes:
            self.db.delete(trx_id)
            self.reload_months()
            self.refresh_table()

    # ===================== TAB BANK =====================
    def _setup_bank_tab(self):
        # Table
        tbl = self.ui.Bank_tableWidget
        tbl.setColumnCount(8)
        tbl.setHorizontalHeaderLabels(
            ["Tanggal", "Jenis", "Dari", "Ke", "Kategori", "Transaksi", "Deskripsi", "Jumlah"]
        )
        hdr = tbl.horizontalHeader()
        hdr.setSectionResizeMode(QHeaderView.Stretch)
        hdr.setStretchLastSection(True)
        tbl.verticalHeader().setVisible(False)

        # Default date
        self.ui.Bank_Input_Tanggal.setCalendarPopup(True)
        self.ui.Bank_Input_Tanggal.setDate(QDate.currentDate())

        # Filter Jenis jadi ada "Semua"
        self.ui.Bank_Filter_Jenis.blockSignals(True)
        self.ui.Bank_Filter_Jenis.clear()
        self.ui.Bank_Filter_Jenis.addItem("Semua Jenis", "ALL")
        self.ui.Bank_Filter_Jenis.addItem("Pemasukan", "INCOME")
        self.ui.Bank_Filter_Jenis.addItem("Pengeluaran", "EXPENSE")
        self.ui.Bank_Filter_Jenis.setCurrentIndex(0)
        self.ui.Bank_Filter_Jenis.blockSignals(False)

        # Connect tombol bank
        self.ui.Bank_Tombol_Tambah.clicked.connect(self.on_bank_add)
        self.ui.Bank_Tombol_Refresh.clicked.connect(self.refresh_bank_table)
        self.ui.Bank_Tombol_Edit.clicked.connect(self.on_bank_edit)
        self.ui.Bank_Tombol_Hapus.clicked.connect(self.on_bank_delete)

        # Filter changes bank
        self.ui.Bank_Filter_Bulan.currentIndexChanged.connect(self.refresh_bank_table)
        self.ui.Bank_Filter_Jenis.currentIndexChanged.connect(self.refresh_bank_table)

        self.reload_bank_months()
        self.refresh_bank_table()

    def _bank_kategori_list(self):
        cb = self.ui.Bank_Input_Kategori
        return [cb.itemText(i) for i in range(cb.count())]

    def reload_bank_months(self):
        current = self.ui.Bank_Filter_Bulan.currentData()

        self.ui.Bank_Filter_Bulan.blockSignals(True)
        self.ui.Bank_Filter_Bulan.clear()
        self.ui.Bank_Filter_Bulan.addItem("Semua Bulan", "ALL")
        for ym in self.db.bank_months():
            self.ui.Bank_Filter_Bulan.addItem(ym, ym)

        idx = self.ui.Bank_Filter_Bulan.findData(current)
        self.ui.Bank_Filter_Bulan.setCurrentIndex(idx if idx >= 0 else 0)
        self.ui.Bank_Filter_Bulan.blockSignals(False)

    def on_bank_add(self):
        tanggal = self.ui.Bank_Input_Tanggal.date().toString("yyyy-MM-dd")
        jenis = map_type_ui_to_db(self.ui.Bank_Input_Jenis.currentText())
        dari = self.ui.Bank_Input_Dari.text().strip()
        ke = self.ui.Bank_Input_Dari_2.text().strip()  # di UI namanya Dari_2, tapi labelnya "Ke"
        kategori = self.ui.Bank_Input_Kategori.currentText().strip()
        transaksi = self.ui.Bank_Input_Transaksi.text().strip()
        deskripsi = self.ui.Bank_Input_Deskripsi.text().strip()
        jumlah = float(self.ui.Bank_Input_Jumlah.value())

        if not transaksi:
            QMessageBox.warning(self, "Validasi", "Transaksi wajib diisi.")
            return
        if jumlah <= 0:
            QMessageBox.warning(self, "Validasi", "Jumlah harus lebih dari 0.")
            return
        if not dari:
            QMessageBox.warning(self, "Validasi", "Field 'Dari' wajib diisi.")
            return
        if not ke:
            QMessageBox.warning(self, "Validasi", "Field 'Ke' wajib diisi.")
            return

        self.db.bank_add(tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah)

        # reset input
        self.ui.Bank_Input_Transaksi.clear()
        self.ui.Bank_Input_Deskripsi.clear()
        self.ui.Bank_Input_Dari.clear()
        self.ui.Bank_Input_Dari_2.clear()
        self.ui.Bank_Input_Jumlah.setValue(0.0)

        self.reload_bank_months()
        self.refresh_bank_table()

    def refresh_bank_table(self):
        month = self.ui.Bank_Filter_Bulan.currentData() or "ALL"
        jenis_filter = self.ui.Bank_Filter_Jenis.currentData() or "ALL"

        rows = self.db.bank_list(month=month, jenis=jenis_filter)

        tbl = self.ui.Bank_tableWidget
        tbl.setRowCount(0)

        for bank_id, tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah in rows:
            r = tbl.rowCount()
            tbl.insertRow(r)

            it_tgl = QTableWidgetItem(tanggal)
            it_tgl.setData(Qt.UserRole, int(bank_id))
            tbl.setItem(r, 0, it_tgl)

            tbl.setItem(r, 1, QTableWidgetItem(map_type_db_to_ui(jenis)))
            tbl.setItem(r, 2, QTableWidgetItem(dari or ""))
            tbl.setItem(r, 3, QTableWidgetItem(ke or ""))
            tbl.setItem(r, 4, QTableWidgetItem(kategori or ""))
            tbl.setItem(r, 5, QTableWidgetItem(transaksi or ""))
            tbl.setItem(r, 6, QTableWidgetItem(deskripsi or ""))

            it_jml = QTableWidgetItem(rupiah(float(jumlah)))
            it_jml.setTextAlignment(Qt.AlignRight | Qt.AlignVCenter)
            it_jml.setData(Qt.UserRole, float(jumlah))
            tbl.setItem(r, 7, it_jml)

        self.refresh_bank_summary()

    def _bank_selected_id(self):
        sel = self.ui.Bank_tableWidget.selectionModel().selectedRows()
        if not sel:
            return None
        row = sel[0].row()
        it = self.ui.Bank_tableWidget.item(row, 0)
        return int(it.data(Qt.UserRole))

    def on_bank_edit(self):
        bank_id = self._bank_selected_id()
        if bank_id is None:
            QMessageBox.information(self, "Info", "Pilih satu transaksi bank dulu.")
            return

        row = self.ui.Bank_tableWidget.selectionModel().selectedRows()[0].row()

        tanggal = self.ui.Bank_tableWidget.item(row, 0).text()
        jenis = map_type_ui_to_db(self.ui.Bank_tableWidget.item(row, 1).text())
        dari = self.ui.Bank_tableWidget.item(row, 2).text()
        ke = self.ui.Bank_tableWidget.item(row, 3).text()
        kategori = self.ui.Bank_tableWidget.item(row, 4).text()
        transaksi = self.ui.Bank_tableWidget.item(row, 5).text()
        deskripsi = self.ui.Bank_tableWidget.item(row, 6).text()
        jumlah = float(self.ui.Bank_tableWidget.item(row, 7).data(Qt.UserRole) or 0.0)

        dlg = BankEditDialog(
            self,
            bank_id=bank_id,
            tanggal=tanggal,
            jenis=jenis,
            dari=dari,
            ke=ke,
            kategori=kategori,
            transaksi=transaksi,
            deskripsi=deskripsi,
            jumlah=jumlah,
            kategori_list=self._bank_kategori_list(),
        )
        
        

        if dlg.exec() == QDialog.Accepted:
            (
                bank_id,
                tanggal,
                jenis,
                dari,
                ke,
                kategori,
                transaksi,
                deskripsi,
                jumlah,
            ) = dlg.values()

            if not transaksi:
                QMessageBox.warning(self, "Validasi", "Transaksi wajib diisi.")
                return
            if jumlah <= 0:
                QMessageBox.warning(self, "Validasi", "Jumlah harus lebih dari 0.")
                return
            if not dari:
                QMessageBox.warning(self, "Validasi", "Field 'Dari' wajib diisi.")
                return
            if not ke:
                QMessageBox.warning(self, "Validasi", "Field 'Ke' wajib diisi.")
                return

            self.db.bank_update(bank_id, tanggal, jenis, dari, ke, kategori, transaksi, deskripsi, jumlah)
            self.reload_bank_months()
            self.refresh_bank_table()

    def on_bank_delete(self):
        bank_id = self._bank_selected_id()
        if bank_id is None:
            QMessageBox.information(self, "Info", "Pilih satu transaksi bank dulu.")
            return

        res = QMessageBox.question(self, "Konfirmasi", "Hapus transaksi bank ini?")
        if res == QMessageBox.Yes:
            self.db.bank_delete(bank_id)
            self.reload_bank_months()
            self.refresh_bank_table()




def main():
    from PySide6.QtWidgets import QApplication
    app = QApplication(sys.argv)
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    QSS_PATH = os.path.join("style.qss")
    app.setStyleSheet(load_qss(QSS_PATH))

    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

