"""
ماژول استایل‌های برنامه
تمامی استایل‌های CSS مانند برنامه در اینجا تعریف می‌شوند
"""

# استایل اصلی برنامه (پس‌زمینه، فونت، ویجت‌ها)
MAIN_STYLESHEET = """
/* استایل پنجره اصلی */
QWidget {
    background-color: #f5f5f5;
    font-family: 'Segoe UI', Arial, sans-serif;
}

/* جعبه‌های گروه */
QGroupBox {
    background-color: #ffffff;
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    margin-top: 10px;
    padding-top: 15px;
    font-weight: bold;
    color: #333333;
}

QGroupBox::title {
    subcontrol-origin: margin;
    left: 10px;
    padding: 0 5px;
}

/* برچسب‌ها */
QLabel {
    color: #555555;
    padding: 2px;
}

/* فیلدهای ورودی - رنگ متن مشکی برای دیده شدن */
QLineEdit, QTextEdit {
    border: 1px solid #cccccc;
    border-radius: 4px;
    padding: 8px;
    background: white;
    color: black;
    selection-background-color: #4CAF50;
    selection-color: white;
}

/* حالت فوکوس فیلدهای ورودی */
QLineEdit:focus, QTextEdit:focus {
    border: 1px solid #4CAF50;
}

/* دکمه‌های عمومی */
QPushButton {
    background-color: #df3131;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    min-width: 80px;
    font-weight: bold;
}

QPushButton:hover {
    background-color: #a81818;
}

QPushButton:pressed {
    background-color: #3d8b40;
}

QPushButton:disabled {
    background-color: #cccccc;
    color: #888888;
}

/* دکمه‌های رادیویی */
QRadioButton {
    padding: 4px;
    spacing: 8px;
}

QRadioButton::indicator {
    width: 16px;
    height: 16px;
}

/* رنگ‌های متن دکمه‌های رادیویی */
#blackRadio {
    color: #000000;
}

#redRadio {
    color: #ff0000;
}

#greenRadio {
    color: #00aa00;
}

#blueRadio {
    color: #0000ff;
}

/* اسکرول بار عمودی */
QScrollBar:vertical {
    width: 12px;
    background: #f1f1f1;
    margin: 0px;
}

QScrollBar::handle:vertical {
    background: #c1c1c1;
    min-height: 20px;
    border-radius: 6px;
}

QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
    height: 0px;
}

/* اسکرول بار افقی */
QScrollBar:horizontal {
    height: 12px;
    background: #f1f1f1;
    margin: 0px;
}

QScrollBar::handle:horizontal {
    background: #c1c1c1;
    min-width: 20px;
    border-radius: 6px;
}
"""

# استایل اختصاصی دکمه اتصال (رنگ سبز)
CONNECT_BUTTON_STYLE = """
QPushButton {
    background-color: #4CAF50;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    min-width: 55px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #0f972e;
}
QPushButton:pressed {
    background-color: #3d8b40;
}
QPushButton:disabled {
    background-color: #cccccc;
    color: #888888;
}
"""

# استایل اختصاصی دکمه قطع اتصال (رنگ قرمز)
DISCONNECT_BUTTON_STYLE = """
QPushButton {
    background-color: #df3131;
    color: white;
    border: none;
    padding: 8px 12px;
    border-radius: 4px;
    min-width: 55px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #a81818;
}
QPushButton:pressed {
    background-color: #3d8b40;
}
QPushButton:disabled {
    background-color: #cccccc;
    color: #888888;
}
"""

# استایل اختصاصی دکمه ارسال (رنگ آبی)
SEND_BUTTON_STYLE = """
QPushButton {
    background-color: #3ac1ec;
    color: white;
    border: none;
    padding: 8px 16px;
    border-radius: 4px;
    min-width: 80px;
    font-weight: bold;
}
QPushButton:hover {
    background-color: #1d8eb2;
}
"""

# استایل ناحیه نمایش چت
CHAT_DISPLAY_STYLE = """
QTextEdit {
    background-color: white;
    border: 1px solid #e0e0e0;
    border-radius: 4px;
    padding: 8px;
    font-family: 'Consolas', 'Courier New', monospace;
    font-size: 18px;
    color: black;
}
"""

# در صورت نیاز می‌توانید استایل‌های دیگر را نیز اینجا اضافه کنید