import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QSpinBox, QDoubleSpinBox, QPushButton, QTableWidget,
    QTableWidgetItem, QMessageBox, QLabel
)
from PyQt6.QtCore import Qt


DB_NAME = "inventory.db"


class InventoryDB:
    def __init__(self, db_name=DB_NAME):
        self.conn = sqlite3.connect(db_name)
        self.create_table()

    def create_table(self):
        cur = self.conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                quantity INTEGER NOT NULL,
                price REAL NOT NULL
            )
            """
        )
        self.conn.commit()

    def get_all(self):
        cur = self.conn.cursor()
        cur.execute("SELECT id, name, quantity, price FROM products")
        return cur.fetchall()

    def add_product(self, name, quantity, price):
        cur = self.conn.cursor()
        cur.execute(
            "INSERT INTO products (name, quantity, price) VALUES (?, ?, ?)",
            (name, quantity, price),
        )
        self.conn.commit()

    def update_product(self, pid, name, quantity, price):
        cur = self.conn.cursor()
        cur.execute(
            "UPDATE products SET name = ?, quantity = ?, price = ? WHERE id = ?",
            (name, quantity, price, pid),
        )
        self.conn.commit()

    def delete_product(self, pid):
        cur = self.conn.cursor()
        cur.execute("DELETE FROM products WHERE id = ?", (pid,))
        self.conn.commit()


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.db = InventoryDB()
        self.setWindowTitle("โปรแกรมจัดการสต็อกสินค้า (PyQt6)")
        self.resize(700, 400)

        # widget หลัก
        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)

        # ฟอร์มกรอกข้อมูล
        form_layout = QHBoxLayout()

        self.name_edit = QLineEdit()
        self.name_edit.setPlaceholderText("ชื่อสินค้า")

        self.qty_spin = QSpinBox()
        self.qty_spin.setRange(0, 100000)
        self.qty_spin.setPrefix("จำนวน: ")

        self.price_spin = QDoubleSpinBox()
        self.price_spin.setRange(0, 1000000)
        self.price_spin.setDecimals(2)
        self.price_spin.setPrefix("ราคา: ")

        form_layout.addWidget(QLabel("ชื่อ:"))
        form_layout.addWidget(self.name_edit)
        form_layout.addWidget(self.qty_spin)
        form_layout.addWidget(self.price_spin)

        main_layout.addLayout(form_layout)

        # ปุ่มควบคุม
        btn_layout = QHBoxLayout()
        self.add_btn = QPushButton("เพิ่มสินค้า")
        self.update_btn = QPushButton("แก้ไขสินค้า")
        self.delete_btn = QPushButton("ลบสินค้า")
        self.clear_btn = QPushButton("ล้างฟอร์ม")

        btn_layout.addWidget(self.add_btn)
        btn_layout.addWidget(self.update_btn)
        btn_layout.addWidget(self.delete_btn)
        btn_layout.addWidget(self.clear_btn)

        main_layout.addLayout(btn_layout)

        # ตารางแสดงข้อมูล
        self.table = QTableWidget()
        self.table.setColumnCount(4)
        self.table.setHorizontalHeaderLabels(["ID", "ชื่อสินค้า", "จำนวน", "ราคา"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.table.setSelectionMode(QTableWidget.SelectionMode.SingleSelection)
        self.table.horizontalHeader().setStretchLastSection(True)

        main_layout.addWidget(self.table)

        # signal/slot
        self.add_btn.clicked.connect(self.add_product)
        self.update_btn.clicked.connect(self.update_product)
        self.delete_btn.clicked.connect(self.delete_product)
        self.clear_btn.clicked.connect(self.clear_form)
        self.table.itemSelectionChanged.connect(self.fill_form_from_table)

        # โหลดข้อมูลครั้งแรก
        self.load_data()

    # โหลดข้อมูลลง table
    def load_data(self):
        self.table.setRowCount(0)
        products = self.db.get_all()
        for row_idx, (pid, name, qty, price) in enumerate(products):
            self.table.insertRow(row_idx)
            self.table.setItem(row_idx, 0, QTableWidgetItem(str(pid)))
            self.table.setItem(row_idx, 1, QTableWidgetItem(name))
            self.table.setItem(row_idx, 2, QTableWidgetItem(str(qty)))
            self.table.setItem(row_idx, 3, QTableWidgetItem(f"{price:.2f}"))

        self.table.resizeColumnsToContents()

    def clear_form(self):
        self.name_edit.clear()
        self.qty_spin.setValue(0)
        self.price_spin.setValue(0.0)
        self.table.clearSelection()

    def get_selected_id(self):
        selected = self.table.selectedItems()
        if not selected:
            return None
        row = selected[0].row()
        item = self.table.item(row, 0)
        if item is None:
            return None
        return int(item.text())

    def fill_form_from_table(self):
        pid = self.get_selected_id()
        if pid is None:
            return
        row = self.table.currentRow()
        name_item = self.table.item(row, 1)
        qty_item = self.table.item(row, 2)
        price_item = self.table.item(row, 3)

        if name_item:
            self.name_edit.setText(name_item.text())
        if qty_item:
            self.qty_spin.setValue(int(qty_item.text()))
        if price_item:
            self.price_spin.setValue(float(price_item.text()))

    def add_product(self):
        name = self.name_edit.text().strip()
        qty = self.qty_spin.value()
        price = self.price_spin.value()

        if not name:
            QMessageBox.warning(self, "ผิดพลาด", "กรุณากรอกชื่อสินค้า")
            return

        self.db.add_product(name, qty, price)
        self.load_data()
        self.clear_form()

    def update_product(self):
        pid = self.get_selected_id()
        if pid is None:
            QMessageBox.warning(self, "ผิดพลาด", "กรุณาเลือกสินค้าที่ต้องการแก้ไขจากตาราง")
            return

        name = self.name_edit.text().strip()
        qty = self.qty_spin.value()
        price = self.price_spin.value()

        if not name:
            QMessageBox.warning(self, "ผิดพลาด", "กรุณากรอกชื่อสินค้า")
            return

        self.db.update_product(pid, name, qty, price)
        self.load_data()
        self.clear_form()

    def delete_product(self):
        pid = self.get_selected_id()
        if pid is None:
            QMessageBox.warning(self, "ผิดพลาด", "กรุณาเลือกสินค้าที่ต้องการลบจากตาราง")
            return

        reply = QMessageBox.question(
            self,
            "ยืนยันการลบ",
            "ต้องการลบสินค้านี้หรือไม่?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.db.delete_product(pid)
            self.load_data()
            self.clear_form()


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
