"""
پنجره اصلی برنامه
این فایل شامل کلاس اصلی پنجره و مدیریت تعامل بین کامپوننت‌ها است
"""

from PyQt6.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QMessageBox
from PyQt6.QtGui import QIcon
from communication import Communicate
from client import ChatClient
from widgets.connection_panel import ConnectionPanel
from widgets.chat_display import ChatDisplay
from widgets.message_input import MessageInput
from styles import MAIN_STYLESHEET


class ChatWindow(QMainWindow):
    """
    کلاس پنجره اصلی برنامه
    مسئول ایجاد رابط کاربری و هماهنگی بین کامپوننت‌های مختلف
    """

    def __init__(self):
        """سازنده کلاس - راه‌اندازی اولیه پنجره"""
        super().__init__()

        # ایجاد شیء ارتباطی برای ارتباط بین نخ‌ها
        self.comm = Communicate()

        # ایجاد کلاینت چت با استفاده از شیء ارتباطی
        self.client = ChatClient(self.comm)

        # تنظیمات اولیه پنجره
        self.setWindowTitle("اپلیکیشن چت")  # عنوان پنجره
        self.setWindowIcon(QIcon("icon.png"))  # آیکون پنجره
        self.setFixedSize(550, 600)  # اندازه ثابت پنجره

        # راه‌اندازی رابط کاربری
        self._init_ui()

        # اتصال سیگنال‌ها
        self._connect_signals()

    def _init_ui(self):
        """راه‌اندازی و تنظیم تمام کامپوننت‌های رابط کاربری"""
        self.setup_main_window()  # تنظیمات پنجره اصلی
        self.create_connection_panel()  # ایجاد پنل اتصال
        self.create_chat_display()  # ایجاد ناحیه نمایش چت
        self.create_message_input()  # ایجاد ناحیه ورودی پیام
        self.apply_styles()  # اعمال استایل‌ها

    def setup_main_window(self):
        """تنظیمات ویجت مرکزی و طرح اصلی پنجره"""
        # ایجاد ویجت مرکزی که همه ویجت‌ها را در بر می‌گیرد
        self.central_widget = QWidget(self)
        self.central_widget.setObjectName("centralWidget")  # نام برای استایل CSS
        self.setCentralWidget(self.central_widget)

        # ایجاد طرح عمودی اصلی برای ویجت مرکزی
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(10, 10, 10, 10)  # حاشیه‌ها
        self.main_layout.setSpacing(10)  # فاصله بین ویجت‌ها

    def apply_styles(self):
        """اعمال استایل اصلی برنامه"""
        self.setStyleSheet(MAIN_STYLESHEET)

    def create_connection_panel(self):
        """ایجاد پنل تنظیمات اتصال"""
        self.connection_panel = ConnectionPanel()
        self.main_layout.addWidget(self.connection_panel)

    def create_chat_display(self):
        """ایجاد ناحیه نمایش پیام‌های چت"""
        self.chat_display = ChatDisplay()
        self.main_layout.addWidget(self.chat_display, 1)  # ضریب کشش 1

    def create_message_input(self):
        """ایجاد ناحیه ورودی پیام"""
        self.message_input = MessageInput()
        self.main_layout.addWidget(self.message_input)

    def _connect_signals(self):
        """اتصال تمام سیگنال‌ها بین کامپوننت‌ها"""
        # اتصال سیگنال ارتباطی به متد نمایش پیام
        self.comm.message_received.connect(self.display_message)

        # اتصال سیگنال‌های پنل اتصال
        self.connection_panel.connect_requested.connect(self._on_connect)
        self.connection_panel.disconnect_requested.connect(self._on_disconnect)

        # اتصال سیگنال‌های ورودی پیام
        self.message_input.message_sent.connect(self._on_send_message)

    def _on_connect(self, ip_address: str, port_number: int, username: str, color: str):
        """
        مدیریت درخواست اتصال به سرور

        آرگومان‌ها:
            ip_address: آدرس IP سرور
            port_number: شماره پورت
            username: نام کاربری
            color: رنگ متن انتخاب شده
        """
        # تلاش برای اتصال به سرور
        if self.client.connect(ip_address, port_number, username, color):
            # در صورت موفقیت، بروزرسانی وضعیت پنل اتصال
            self.connection_panel.set_connected_state(True)
            self.message_input.set_connected_state(True)
        else:
            # در صورت خطا، نمایش پیام خطا
            QMessageBox.critical(self, "خطا", "اتصال به سرور انجام نشد")

    def _on_disconnect(self):
        """مدیریت درخواست قطع اتصال از سرور"""
        self.client.disconnect()  # قطع اتصال کلاینت
        self.connection_panel.set_connected_state(False)  # بروزرسانی پنل
        self.message_input.set_connected_state(False)  # غیرفعال کردن ورودی
        self.chat_display.append_message("اتصال از سرور قطع شد")  # نمایش پیام در چت

    def _on_send_message(self, message: str):
        """
        مدیریت ارسال پیام

        آرگومان‌ها:
            message: متن پیام برای ارسال
        """
        if self.client.send_message(message):
            self.message_input.clear()  # پاک کردن فیلد ورودی

    def display_message(self, message: str):
        """
        نمایش پیام دریافتی در ناحیه چت

        آرگومان‌ها:
            message: پیام خام دریافتی از سرور
        """
        self.chat_display.display_message(message)