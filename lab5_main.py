import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QSpinBox,
    QDateEdit, QComboBox, QPushButton, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QHBoxLayout, QGroupBox,
    QDoubleSpinBox, QMessageBox, QHeaderView
)
from PySide6.QtCore import Qt, QDate


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Управление поставками молочной продукции")
        self.resize(1100, 600)

        formGroup = QGroupBox("Добавить запись о поставке")

        clientLabel = QLabel("Клиент:")
        self.clientEdit = QLineEdit()
        self.clientEdit.setPlaceholderText("Название клиента")

        productLabel = QLabel("Продукт:")
        self.productCombo = QComboBox()
        self.productCombo.addItems([
            "Молоко 2,5%", "Молоко 3,2%", "Кефир 1%",
            "Сметана 20%", "Творог 5%", "Йогурт натуральный",
            "Масло сливочное 82,5%", "Сыр твёрдый"
        ])

        quantityLabel = QLabel("Количество (шт.):")
        self.quantitySpin = QSpinBox()
        self.quantitySpin.setRange(1, 99999)
        self.quantitySpin.setValue(1)

        priceLabel = QLabel("Цена за ед. (руб.):")
        self.priceSpin = QDoubleSpinBox()
        self.priceSpin.setRange(0.01, 99999.99)
        self.priceSpin.setValue(50.00)
        self.priceSpin.setDecimals(2)

        dateLabel = QLabel("Дата поставки:")
        self.dateEdit = QDateEdit()
        self.dateEdit.setCalendarPopup(True)
        self.dateEdit.setDate(QDate.currentDate())

        statusLabel = QLabel("Статус:")
        self.statusCombo = QComboBox()
        self.statusCombo.addItems([
            "Принят", "На сборке", "В пути", "Доставлен", "Отменён"
        ])

        addButton = QPushButton("Добавить запись")
        addButton.clicked.connect(self.add_record)
        deleteButton = QPushButton("Удалить выбранное")
        deleteButton.clicked.connect(self.delete_record)

        formLayout = QHBoxLayout()
        for w in [clientLabel, self.clientEdit, productLabel, self.productCombo,
                  quantityLabel, self.quantitySpin, priceLabel, self.priceSpin,
                  dateLabel, self.dateEdit, statusLabel, self.statusCombo]:
            formLayout.addWidget(w)
        formLayout.addWidget(addButton)
        formLayout.addWidget(deleteButton)
        formGroup.setLayout(formLayout)

        tableGroup = QGroupBox("Журнал поставок")
        self.table = QTableWidget(0, 7)
        self.table.setHorizontalHeaderLabels([
            "Клиент", "Продукт", "Кол-во", "Цена, руб.",
            "Сумма, руб.", "Дата поставки", "Статус"
        ])
        self.table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        tableLayout = QVBoxLayout()
        tableLayout.addWidget(self.table)
        tableGroup.setLayout(tableLayout)

        mainLayout = QVBoxLayout(self)
        mainLayout.addWidget(formGroup)
        mainLayout.addWidget(tableGroup)

    def add_record(self):
        client = self.clientEdit.text().strip()
        if not client:
            QMessageBox.warning(self, "Ошибка", "Введите название клиента!")
            return
        product = self.productCombo.currentText()
        qty = self.quantitySpin.value()
        price = self.priceSpin.value()
        total = qty * price
        date_str = self.dateEdit.date().toString("dd.MM.yyyy")
        status = self.statusCombo.currentText()

        row = self.table.rowCount()
        self.table.insertRow(row)
        values = [client, product, str(qty), f"{price:.2f}",
                  f"{total:.2f}", date_str, status]
        for col, val in enumerate(values):
            item = QTableWidgetItem(val)
            item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, col, item)
        self.clientEdit.clear()

    def delete_record(self):
        row = self.table.currentRow()
        if row >= 0:
            self.table.removeRow(row)
        else:
            QMessageBox.information(self, "Информация", "Выберите строку для удаления.")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
