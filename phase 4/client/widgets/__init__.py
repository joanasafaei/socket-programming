"""
پکیج ویجت‌های گرافیکی
این فایل ماژول‌های قابل دسترس از پکیج را تعریف می‌کند
"""

# استفاده از ایمپورت نسبی (نقطه دار) برای داخل پکیج
from .main_window import ChatWindow
from .connection_panel import ConnectionPanel
from .chat_display import ChatDisplay
from .message_input import MessageInput

# تعریف لیست ماژول‌های قابل دسترس هنگام استفاده از 'from widgets import *'
__all__ = ['ChatWindow', 'ConnectionPanel', 'ChatDisplay', 'MessageInput']