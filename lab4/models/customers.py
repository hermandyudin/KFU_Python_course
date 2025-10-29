from typing import List, Optional
from .address import Address
from .base import Order
from .exceptions import InvalidOrderError


class Customer:
    """Класс для представления клиента"""

    def __init__(self, name: str, email: str, phone: str, address: Optional[Address] = None):
        self._name = name
        self._email = email
        self._phone = phone
        self._address = address
        self._order_history: List[Order] = []

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str):
        self._name = value

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str):
        self._email = value

    @property
    def phone(self) -> str:
        return self._phone

    @phone.setter
    def phone(self, value: str):
        self._phone = value

    @property
    def address(self) -> Optional[Address]:
        return self._address

    @address.setter
    def address(self, value: Address):
        self._address = value

    def place_order(self, order: Order):
        """Создает заказ и добавляет его в историю"""
        if not self._address:
            raise InvalidOrderError("Не указан адрес доставки")
        self._order_history.append(order)
        return order

    def get_order_history(self) -> List[Order]:
        """Возвращает историю заказов"""
        return self._order_history.copy()

    def to_dict(self):
        """Преобразует объект в словарь для сериализации"""
        data = {
            'name': self._name,
            'email': self._email,
            'phone': self._phone
        }
        if self._address:
            data['address'] = self._address.to_dict()
        return data

    def __str__(self):
        return f"Клиент: {self._name}, Email: {self._email}"
