from datetime import datetime, timedelta
from .base import Order
from ..interfaces import Trackable, Reportable
from ..mixins.mixins import LoggingMixin, NotificationMixin
from .exceptions import InvalidOrderError


class OnlineOrder(Order, Trackable, Reportable, LoggingMixin, NotificationMixin):
    """Класс для онлайн-заказов"""

    def __init__(self, order_id: str, customer: 'Customer', order_date: datetime,
                 payment_method: str, status: str = "Создан"):
        Order.__init__(self, order_id, customer, order_date, status)
        LoggingMixin.__init__(self)
        self._payment_method = payment_method

    @property
    def payment_method(self) -> str:
        return self._payment_method

    @payment_method.setter
    def payment_method(self, value: str):
        if value not in ['credit_card', 'paypal', 'bank_transfer']:
            raise InvalidOrderError("Некорректный способ оплаты")
        self._payment_method = value

    def calculate_total(self) -> float:
        """Расчет стоимости с учетом комиссии за онлайн-оплату"""
        base_total = sum(item['price'] * item['quantity'] for item in self._items)
        # Добавляем комиссию 2% для онлайн-заказов
        return base_total * 1.02

    def track_status(self) -> str:
        """Реализация интерфейса Trackable"""
        delivery_date = self._order_date + timedelta(days=7)
        return f"Статус: {self._status}, Ожидаемая дата доставки: {delivery_date.strftime('%Y-%m-%d')}"

    def generate_invoice(self) -> str:
        """Реализация интерфейса Reportable"""
        total = self.calculate_total()
        return f"Счет для заказа №{self._order_id}: {total:.2f} руб. (Способ оплаты: {self._payment_method})"

    def __str__(self):
        return f"Онлайн-заказ №{self._order_id}, Способ оплаты: {self._payment_method}"


class PhoneOrder(Order, Trackable, Reportable, LoggingMixin, NotificationMixin):
    """Класс для заказов по телефону"""

    def __init__(self, order_id: str, customer: 'Customer', order_date: datetime,
                 operator_name: str, status: str = "Создан"):
        Order.__init__(self, order_id, customer, order_date, status)
        LoggingMixin.__init__(self)
        self._operator_name = operator_name

    @property
    def operator_name(self) -> str:
        return self._operator_name

    @operator_name.setter
    def operator_name(self, value: str):
        self._operator_name = value

    def calculate_total(self) -> float:
        """Расчет стоимости с учетом скидки для телефонных заказов"""
        base_total = sum(item['price'] * item['quantity'] for item in self._items)
        # Скидка 5% для телефонных заказов
        return base_total * 0.95

    def track_status(self) -> str:
        """Реализация интерфейса Trackable"""
        return f"Статус: {self._status}, Оператор: {self._operator_name}"

    def generate_invoice(self) -> str:
        """Реализация интерфейса Reportable"""
        total = self.calculate_total()
        return f"Счет для заказа №{self._order_id}: {total:.2f} руб. (Оператор: {self._operator_name})"

    def __str__(self):
        return f"Телефонный заказ №{self._order_id}, Оператор: {self._operator_name}"


class StoreOrder(Order, Trackable, Reportable, LoggingMixin, NotificationMixin):
    """Класс для заказов в магазине"""

    def __init__(self, order_id: str, customer: 'Customer', order_date: datetime,
                 store_location: str, status: str = "Создан"):
        Order.__init__(self, order_id, customer, order_date, status)
        LoggingMixin.__init__(self)
        self._store_location = store_location

    @property
    def store_location(self) -> str:
        return self._store_location

    @store_location.setter
    def store_location(self, value: str):
        self._store_location = value

    def calculate_total(self) -> float:
        """Расчет стоимости без дополнительных сборов"""
        return sum(item['price'] * item['quantity'] for item in self._items)

    def track_status(self) -> str:
        """Реализация интерфейса Trackable"""
        return f"Статус: {self._status}, Магазин: {self._store_location}"

    def generate_invoice(self) -> str:
        """Реализация интерфейса Reportable"""
        total = self.calculate_total()
        return f"Счет для заказа №{self._order_id}: {total:.2f} руб. (Магазин: {self._store_location})"

    def __str__(self):
        return f"Заказ в магазине №{self._order_id}, Магазин: {self._store_location}"
