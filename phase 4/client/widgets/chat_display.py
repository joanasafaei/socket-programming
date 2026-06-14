"""
ناحیه نمایش پیام‌های چت
این فایل شامل ویجت نمایش پیام‌ها با قالب‌بندی مناسب است
"""

from PyQt6.QtWidgets import QGroupBox, QVBoxLayout, QTextEdit
from datetime import datetime  # برای دریافت زمان جاری
from styles import CHAT_DISPLAY_STYLE


class ChatDisplay(QGroupBox):
    """
    ناحیه نمایش پیام‌های چت
    یک ناحیه متنی فقط خواندنی با قابلیت نمایش متن رنگی و فرمت‌بندی HTML
    """

    def __init__(self):
        """سازنده کلاس - راه‌اندازی ناحیه نمایش"""
        super().__init__("پیام‌های چت")  # عنوان جعبه گروه
        self._init_ui()  # راه‌اندازی رابط کاربری

    def _init_ui(self):
        """راه‌اندازی رابط کاربری ناحیه نمایش"""
        layout = QVBoxLayout()  # طرح عمودی

        # ایجاد ناحیه متنی برای نمایش پیام‌ها
        self.display = QTextEdit()
        self.display.setStyleSheet(CHAT_DISPLAY_STYLE)  # اعمال استایل
        self.display.setReadOnly(True)  # فقط خواندنی - کاربر نمی‌تواند ویرایش کند
        self.display.setAcceptRichText(True)  # پذیرش متن غنی (HTML)

        layout.addWidget(self.display)
        self.setLayout(layout)

    def display_message(self, message: str):
        """
        نمایش پیام در ناحیه چت با قالب‌بندی مناسب

        آرگومان‌ها:
            message: پیام خام دریافتی از سرور
        """
        # --- بررسی پیام خصوصی ---
        # پیام‌های خصوصی با فرمت "[PM from username] message" ارسال می‌شوند
        if message.startswith("[PM from "):
            # استخراج نام فرستنده
            sender = message.split("]")[0][9:]  # "[PM from " طول 9 کاراکتر دارد
            # استخراج متن پیام
            msg = message.split("]")[1].strip()
            # ساخت HTML با رنگ بنفش برای پیام خصوصی
            html = f'<span style="color:purple"><b>خصوصی از {sender}:</b> {msg}</span> ({self._get_timestamp()})'
            self.display.append(html)
            return

        # تبدیل خطوط جدید به تگ‌های HTML <br> برای نمایش صحیح
        message = message.replace("\n", "<br>")

        # --- بررسی پیام با رنگ ---
        # پیام‌های معمولی با فرمت "username|color|message" ارسال می‌شوند
        if "|" in message:
            parts = message.split("|", 2)  # حداکثر 2 بار تقسیم کن
            if len(parts) == 3:
                username, color, msg = parts
                # ساخت HTML با رنگ متن انتخابی کاربر
                html = f'<span style="color:{color}"><b>{username}:</b> {msg}</span> ({self._get_timestamp()})'
                self.display.append(html)
                return

        # --- نمایش پیش‌فرض برای متن ساده ---
        # استفاده از تگ <pre> برای حفظ فاصله‌ها و قالب متن
        self.display.append(f"<pre>{message}</pre>")

    def append_message(self, text: str):
        """
        افزودن یک پیام سیستمی ساده (مثل پیام قطع اتصال)

        آرگومان‌ها:
            text: متن پیام برای نمایش
        """
        self.display.append(f'<span style="color:gray">{text} ({self._get_timestamp()})</span>')

    def clear(self):
        """پاک کردن تمام پیام‌های ناحیه نمایش"""
        self.display.clear()

    def _get_timestamp(self) -> str:
        """
        دریافت زمان جاری به صورت فرمت شده

        بازگشت:
            زمان به صورت "ساعت:دقیقه"
        """
        return datetime.now().strftime("%H:%M")