import logging
from datetime import datetime


class LoggingMixin:
    """Миксин для логирования действий с заказами"""

    def __init__(self):
        self.logger = logging.getLogger(self.__class__.__name__)

    def log_action(self, action: str, order_id: str):
        """Логирует действие с заказом"""
        log_message = f"Заказ №{order_id} обновлен: {action} в {datetime.now()}"
        self.logger.info(log_message)
        print(f"[LOG] {log_message}")


class NotificationMixin:
    """Миксин для отправки уведомлений"""

    def send_notification(self, order_id: str, message: str):
        """Отправляет уведомление о заказе"""
        notification = f"Уведомление для заказа №{order_id}: {message}"
        print(f"[NOTIFICATION] {notification}")
        return notification
