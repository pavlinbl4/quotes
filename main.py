import re
import sys

from PyQt6.QtWidgets import QApplication
from loguru import logger

# Добавляем обработчик для файла (только выбранная информация)
logger.add(
    "file.log",
    level="DEBUG",
    retention="1 days")


class ChangeQuotes:
    _app = None  # Классовая переменная для QApplication

    @classmethod
    def get_application(cls):
        if cls._app is None:
            cls._app = QApplication(sys.argv)
        return cls._app

    @staticmethod
    def paste_from_clipboard() -> str:
        app = QApplication.instance() or QApplication(sys.argv)
        clipboard = app.clipboard()
        return clipboard.text()

    @staticmethod
    def paste_to_clipboard(text_to_clipboard):
        app = QApplication.instance() or QApplication(sys.argv)
        clipboard = app.clipboard()
        clipboard.setText(text_to_clipboard)

    def change_quotes(self):
        try:
            text = self.paste_from_clipboard()
            if not text:
                logger.warning("Clipboard is empty or contains no text")
                return ""

            # Улучшенное регулярное выражение
            corrected = re.sub(r'([“”"])(.*?)(?<!\\)\1', r'«\2»', text)
            logger.debug(f"Original: {text}\nCorrected: {corrected}")

            self.paste_to_clipboard(corrected)
            return corrected
        except Exception as e:
            logger.error(f"Error in change_quotes: {e}")
            raise


if __name__ == "__main__":
    changer = ChangeQuotes()
    result = changer.change_quotes()
    print(result)
