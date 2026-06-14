"""
پنل تنظیمات اتصال
این فایل شامل ویجت‌های مربوط به تنظیمات سرور و اتصال است
"""

from PyQt6.QtWidgets import (
    QGroupBox, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QRadioButton, QMessageBox
)
from PyQt6.QtCore import pyqtSignal
from PyQt6.QtGui import QIntValidator
import socket  # برای دریافت IP محلی
from styles import CONNECT_BUTTON_STYLE, DISCONNECT_BUTTON_STYLE


class ConnectionPanel(QGroupBox):
    """
    پنل تنظیمات اتصال
    شامل فیلدهای سرور، پورت، نام کاربری، انتخاب رنگ و دکمه‌های اقدام
    """

    # سیگنال‌های سفارشی برای ارتباط با پنجره اصلی
    connect_requested = pyqtSignal(str, int, str, str)  # درخواست اتصال
    disconnect_requested = pyqtSignal()  # درخواست قطع اتصال

    def __init__(self):
        """سازنده کلاس - راه‌اندازی اولیه پنل"""
        super().__init__("تنظیمات اتصال")  # عنوان جعبه گروه
        self._init_ui()  # راه‌اندازی رابط کاربری

    def _init_ui(self):
        """راه‌اندازی تمام کامپوننت‌های رابط کاربری"""
        layout = QGridLayout()  # استفاده از طرح جدولی برای چیدمان دقیق

        # دریافت آدرس IP محلی برای مقدار پیش‌فرض
        local_ip = socket.gethostbyname(socket.gethostname())

        # ---- فیلد آدرس سرور ----
        self.server_input = QLineEdit()
        self.server_input.setText(local_ip)
        self.server_input.setPlaceholderText(local_ip)

        # ---- فیلد شماره پورت ----
        self.port_input = QLineEdit()
        self.port_input.setText("12345")  # پورت پیش‌فرض
        self.port_input.setPlaceholderText("12345")
        # محدودیت ورودی به اعداد معتبر پورت (1 تا 65535)
        self.port_input.setValidator(QIntValidator(1, 65535))

        # ---- فیلد نام کاربری ----
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("نام کاربری خود را وارد کنید")

        # اضافه کردن ویجت‌ها به طرح جدولی
        layout.addWidget(QLabel("آدرس سرور:"), 0, 0)
        layout.addWidget(self.server_input, 0, 1)
        layout.addWidget(QLabel("پورت:"), 0, 2)
        layout.addWidget(self.port_input, 0, 3)
        layout.addWidget(QLabel("نام کاربری:"), 1, 0)
        layout.addWidget(self.username_input, 1, 1, 1, 3)

        # ---- بخش انتخاب رنگ متن ----
        self._create_color_selection(layout)

        # ---- بخش دکمه‌های اقدام ----
        self._create_action_buttons(layout)

        # اعمال طرح به جعبه گروه
        self.setLayout(layout)

    def _create_color_selection(self, parent_layout):
        """
        ایجاد دکمه‌های رادیویی انتخاب رنگ متن

        آرگومان‌ها:
            parent_layout: طرح والد برای افزودن ویجت‌ها
        """
        # دکمه رادیویی مشکی (پیش‌فرض)
        self.black_radio = QRadioButton("مشکی")
        self.black_radio.setObjectName("blackRadio")
        self.black_radio.setChecked(True)  # انتخاب شده به عنوان پیش‌فرض

        # دکمه رادیویی قرمز
        self.red_radio = QRadioButton("قرمز")
        self.red_radio.setObjectName("redRadio")

        # دکمه رادیویی سبز
        self.green_radio = QRadioButton("سبز")
        self.green_radio.setObjectName("greenRadio")

        # دکمه رادیویی آبی
        self.blue_radio = QRadioButton("آبی")
        self.blue_radio.setObjectName("blueRadio")

        # ایجاد طرح افقی برای چیدمان رنگ‌ها
        color_layout = QHBoxLayout()
        color_layout.addWidget(QLabel("رنگ متن:"))
        color_layout.addWidget(self.black_radio)
        color_layout.addWidget(self.red_radio)
        color_layout.addWidget(self.green_radio)
        color_layout.addWidget(self.blue_radio)
        color_layout.addStretch()  # اضافه کردن فاصله کشسان برای چیدمان بهتر

        # اضافه کردن به طرح والد
        parent_layout.addLayout(color_layout, 2, 0, 1, 2)

    def _create_action_buttons(self, parent_layout):
        """
        ایجاد دکمه‌های اتصال و قطع اتصال

        آرگومان‌ها:
            parent_layout: طرح والد برای افزودن ویجت‌ها
        """
        # دکمه اتصال
        self.connect_button = QPushButton("اتصال")
        self.connect_button.setStyleSheet(CONNECT_BUTTON_STYLE)
        self.connect_button.clicked.connect(self._on_connect_clicked)

        # دکمه قطع اتصال (ابتدا غیرفعال)
        self.disconnect_button = QPushButton("قطع اتصال")
        self.disconnect_button.setStyleSheet(DISCONNECT_BUTTON_STYLE)
        self.disconnect_button.setEnabled(False)
        self.disconnect_button.clicked.connect(self.disconnect_requested.emit)

        # ایجاد طرح افقی برای دکمه‌ها (چپ‌چین)
        button_layout = QHBoxLayout()
        button_layout.addStretch()  # فاصله کشسان برای چپ‌چین کردن
        button_layout.addWidget(self.connect_button)
        button_layout.addWidget(self.disconnect_button)

        # اضافه کردن به طرح والد
        parent_layout.addLayout(button_layout, 2, 2, 1, 2)

    def _on_connect_clicked(self):
        """
        مدیریت کلیک روی دکمه اتصال
        اعتبارسنجی ورودی‌ها و انتشار سیگنال اتصال
        """
        # دریافت مقادیر از فیلدها
        ip_address = self.server_input.text()
        port_text = self.port_input.text()
        username = self.username_input.text()

        # اعتبارسنجی اولیه - بررسی پر بودن فیلدها
        if not all([username, ip_address, port_text]):
            QMessageBox.warning(self, "اخطار", "لطفاً تمام فیلدها را پر کنید.")
            return

        # تبدیل پورت به عدد صحیح
        try:
            port_number = int(port_text)
        except ValueError:
            QMessageBox.warning(self, "اخطار", "شماره پورت نامعتبر است.")
            return

        # دریافت رنگ انتخاب شده
        color = self.get_selected_color()

        # انتشار سیگنال اتصال با پارامترها
        self.connect_requested.emit(ip_address, port_number, username, color)

    def get_selected_color(self) -> str:
        """
        دریافت رنگ متن انتخاب شده

        بازگشت:
            نام رنگ به صورت رشته ('black', 'red', 'green', 'blue')
        """
        if self.red_radio.isChecked():
            return "red"
        elif self.green_radio.isChecked():
            return "green"
        elif self.blue_radio.isChecked():
            return "blue"
        return "black"  # پیش‌فرض مشکی

    def set_connected_state(self, is_connected: bool):
        """
        بروزرسانی وضعیت رابط کاربری بر اساس وضعیت اتصال

        آرگومان‌ها:
            is_connected: وضعیت اتصال (True = متصل، False = قطع)
        """
        # فعال/غیرفعال کردن دکمه‌ها
        self.connect_button.setEnabled(not is_connected)
        self.disconnect_button.setEnabled(is_connected)

        # در حالت اتصال، فیلدها غیرفعال می‌شوند
        enabled = not is_connected
        self.server_input.setEnabled(enabled)
        self.port_input.setEnabled(enabled)
        self.username_input.setEnabled(enabled)
        self.black_radio.setEnabled(enabled)
        self.red_radio.setEnabled(enabled)
        self.green_radio.setEnabled(enabled)
        self.blue_radio.setEnabled(enabled)