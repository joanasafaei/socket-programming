"""
توابع کمکی عمومی
این فایل شامل توابعی است که در بخش‌های مختلف برنامه استفاده می‌شوند
"""

from datetime import datetime  # برای کار با زمان


def get_timestamp() -> str:
    """
    دریافت زمان جاری به صورت فرمت شده

    بازگشت:
        زمان به صورت "ساعت:دقیقه" (مثال: "14:30")

    مثال:
        >>> get_timestamp()
        '14:30'
    """
    return datetime.now().strftime("%H:%M")


def validate_port(port_str: str) -> bool:
    """
    اعتبارسنجی شماره پورت

    بررسی می‌کند که آیا رشته وارد شده یک شماره پورت معتبر است یا خیر
    پورت معتبر باید عددی بین 1 تا 65535 باشد

    آرگومان‌ها:
        port_str: شماره پورت به صورت رشته

    بازگشت:
        bool: در صورت معتبر بودن True، در غیر این صورت False

    مثال:
        >>> validate_port("12345")
        True
        >>> validate_port("99999")
        False
        >>> validate_port("abc")
        False
    """
    try:
        port = int(port_str)  # تلاش برای تبدیل به عدد صحیح
        return 1 <= port <= 65535  # بررسی محدوده معتبر پورت
    except ValueError:
        return False  # اگر قابل تبدیل به عدد نبود


def validate_ip(ip_str: str) -> bool:
    """
    اعتبارسنجی اولیه فرمت آدرس IP

    بررسی می‌کند که آیا رشته وارد شده فرمت آدرس IP نسخه 4 را دارد
    فرمت معتبر: چهار عدد بین 0 تا 255 که با نقطه جدا شده باشند

    توجه: این تابع فقط فرمت را بررسی می‌کند، نه اینکه IP واقعاً وجود داشته باشد

    آرگومان‌ها:
        ip_str: آدرس IP به صورت رشته

    بازگشت:
        bool: در صورت داشتن فرمت معتبر True، در غیر این صورت False

    مثال:
        >>> validate_ip("192.168.1.1")
        True
        >>> validate_ip("256.1.1.1")
        False
        >>> validate_ip("192.168.1")
        False
    """
    # تقسیم IP به بخش‌ها با جداکننده نقطه
    parts = ip_str.split('.')

    # آدرس IP معتبر باید دقیقاً 4 بخش داشته باشد
    if len(parts) != 4:
        return False

    try:
        # بررسی می‌کند هر بخش عددی بین 0 تا 255 باشد
        return all(0 <= int(part) <= 255 for part in parts)
    except ValueError:
        return False  # اگر هر بخش قابل تبدیل به عدد نبود