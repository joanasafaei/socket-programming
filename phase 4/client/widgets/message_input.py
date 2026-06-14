"""
ناحیه ورودی پیام
این فایل شامل ویجت ورودی متن و دکمه ارسال پیام است
"""

from PyQt6.QtWidgets import QGroupBox, QHBoxLayout, QLineEdit, QPushButton
from PyQt6.QtCore import pyqtSignal
from styles import SEND_BUTTON_STYLE


class MessageInput(QGroupBox):
    """
    ناحیه ورودی پیام
    شامل یک فیلد متنی برای تایپ پیام و دکمه ارسال
    """

    # سیگنال برای ارسال پیام به پنجره اصلی
    message_sent = pyqtSignal(str)

    def __init__(self):
        """سازنده کلاس - راه‌اندازی ناحیه ورودی"""
        super().__init__("ارسال پیام")  # عنوان جعبه گروه
        self._init_ui()  # راه‌اندازی رابط کاربری

    def _init_ui(self):
        """راه‌اندازی رابط کاربری ناحیه ورودی"""
        layout = QHBoxLayout()  # طرح افقی (فیلد ورودی و دکمه در کنار هم)

        # فیلد ورودی متن
        self.message_input = QLineEdit()
        self.message_input.setPlaceholderText("پیام خود را اینجا تایپ کنید...")
        # اتصال کلید Enter به تابع ارسال
        self.message_input.returnPressed.connect(self._on_send)

        # دکمه ارسال
        self.send_button = QPushButton("ارسال")
        self.send_button.setStyleSheet(SEND_BUTTON_STYLE)
        self.send_button.setEnabled(False)  # ابتدا غیرفعال (تا زمانی که متصل نشده)
        self.send_button.clicked.connect(self._on_send)

        # اضافه کردن ویجت‌ها به طرح
        layout.addWidget(self.message_input)
        layout.addWidget(self.send_button)

        self.setLayout(layout)

    def _on_send(self):
        """
        مدیریت کلیک دکمه ارسال یا فشردن کلید Enter
        حذف فاصله‌های خالی ابتدا و انتها و ارسال پیام غیر خالی
        """
        message = self.message_input.text().strip()  # حذف فاصله‌های اضافی
        if message:  # فقط اگر پیام خالی نبود
            self.message_sent.emit(message)  # انتشار سیگنال با پیام

    def clear(self):
        """پاک کردن فیلد ورودی پیام"""
        self.message_input.clear()

    def set_connected_state(self, is_connected: bool):
        """
        فعال/غیرفعال کردن ورودی بر اساس وضعیت اتصال

        آرگومان‌ها:
            is_connected: وضعیت اتصال (True = متصل، False = قطع)
        """
        self.send_button.setEnabled(is_connected)
        self.message_input.setEnabled(is_connected)

    def set_enabled(self, is_connected: bool):
        """
        نام مستعار برای set_connected_state
        برای سازگاری با نام‌گذاری قبلی
        """
        self.set_connected_state(is_connected)