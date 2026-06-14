"""Entry point for the Chat Application."""
import sys
from PyQt6.QtWidgets import QApplication
from widgets.main_window import ChatWindow


def main():
    """Initialize and run the application."""
    app = QApplication(sys.argv)
    app.setStyle("fusion")  # Use Fusion style for consistent cross-platform look

    window = ChatWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()