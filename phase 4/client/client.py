"""
ماژول کلاینت شبکه
مدیریت اتصال سوکت و ارتباط با سرور چت
"""

import socket
import threading
from communication import Communicate


class ChatClient:
    """
    کلاس مدیریت کلاینت چت
    مسئول برقراری اتصال، ارسال و دریافت پیام‌ها از سرور
    """

    def __init__(self, comm: Communicate):
        # سوکت TCP
        self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        # شیء ارتباط با GUI
        self.comm = comm

        # نخ دریافت پیام
        self.receive_thread = None

        # وضعیت اتصال
        self.is_connected = False

        # نام کاربر
        self.username = ""

    def connect(self, ip_address: str, port_number: int, username: str, color: str) -> bool:
        try:
            # ساخت سوکت جدید (برای reconnect)
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

            # اتصال به سرور
            self.socket.connect((ip_address, port_number))

            # ذخیره نام کاربر
            self.username = username

            # ارسال نام و رنگ
            self.socket.send(f"{username}|{color}".encode('utf-8'))

            self.is_connected = True

            # شروع نخ دریافت پیام
            self.receive_thread = threading.Thread(target=self._receive_messages)
            self.receive_thread.daemon = True
            self.receive_thread.start()

            return True

        except Exception:
            return False

    def _receive_messages(self):
     while self.is_connected:
        try:
            message = self.socket.recv(1024).decode('utf-8')

            if not message:
                self.comm.message_received.emit(
                    f"SYSTEM|black|Connection lost for {self.username}."
                )
                break

            # خطای سرور (مثلاً نام کاربری تکراری)
            if message.startswith("ERROR|"):
                error_text = message.split("|", 1)[1]
                self.comm.message_received.emit(
                    f"SYSTEM|red|{error_text}"
                )
                break

            # خروج کاربر
            if message.lower() == "/exit":
                self.comm.message_received.emit(
                    f"SYSTEM|black|{self.username} left the chat."
                )
                break

            # پیام عادی
            self.comm.message_received.emit(message)

        except Exception:
            self.comm.message_received.emit(
                f"SYSTEM|black|Connection lost for {self.username}."
            )
            break

     self.disconnect()


    def send_message(self, message: str) -> bool:
        if message and self.is_connected:
            try:
                self.socket.send(message.encode('utf-8'))
                return True
            except Exception:
                self.disconnect()

        return False

    def disconnect(self):
        if self.is_connected:
            try:
                self.socket.send("/exit".encode('utf-8'))
            except Exception:
                pass

            try:
                self.socket.close()
            except Exception:
                pass

            self.is_connected = False

    @property
    def connected(self) -> bool:
        return self.is_connected
