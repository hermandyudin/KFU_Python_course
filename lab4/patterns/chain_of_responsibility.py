from ..models.base import Order
from ..models.exceptions import PermissionDeniedError


class CancellationHandler:
    """Базовый класс для обработчиков цепочки ответственности"""

    def __init__(self, successor=None):
        self._successor = successor

    def handle_cancellation(self, order: Order, user_role: str):
        """Обрабатывает запрос на отмену"""
        if self._successor:
            return self._successor.handle_cancellation(order, user_role)
        raise PermissionDeniedError("Отмена заказа невозможна")


class CallCenterOperator(CancellationHandler):
    """Обработчик для оператора колл-центра"""

    def handle_cancellation(self, order: Order, user_role: str):
        if user_role == "operator" and order.status in ["Создан", "Обрабатывается"]:
            order.status = "Отменен"
            order.log_action("Отменен оператором", order.order_id)
            return "Заказ отменен оператором"
        return super().handle_cancellation(order, user_role)


class Manager(CancellationHandler):
    """Обработчик для менеджера"""

    def handle_cancellation(self, order: Order, user_role: str):
        if user_role == "manager" and order.status in ["Отправлен", "В пути"]:
            order.status = "Отменен"
            order.log_action("Отменен менеджером", order.order_id)
            return "Заказ отменен менеджером"
        return super().handle_cancellation(order, user_role)


class Admin(CancellationHandler):
    """Обработчик для администратора"""

    def handle_cancellation(self, order: Order, user_role: str):
        if user_role == "admin":
            order.status = "Отменен"
            order.log_action("Отменен администратором", order.order_id)
            return "Заказ отменен администратором"
        return super().handle_cancellation(order, user_role)
