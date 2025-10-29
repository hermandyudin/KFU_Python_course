from abc import abstractmethod
from datetime import datetime
from typing import List, Dict, Any
from ..meta import OrderMeta
from .exceptions import InvalidOrderError


class Order(metaclass=OrderMeta):
    """Абстрактный базовый класс для заказов"""

    def __init__(self, order_id: str, customer: 'Customer', order_date: datetime,
                 status: str = "Создан"):
        self._order_id = order_id
        self._customer = customer
        self._order_date = order_date
        self._status = status
        self._items: List[Dict[str, Any]] = []

    @property
    def order_id(self) -> str:
        return self._order_id

    @order_id.setter
    def order_id(self, value: str):
        if not value:
            raise InvalidOrderError("ID заказа не может быть пустым")
        self._order_id = value

    @property
    def customer(self) -> 'Customer':
        return self._customer

    @customer.setter
    def customer(self, value: 'Customer'):
        self._customer = value

    @property
    def order_date(self) -> datetime:
        return self._order_date

    @order_date.setter
    def order_date(self, value: datetime):
        self._order_date = value

    @property
    def status(self) -> str:
        return self._status

    @status.setter
    def status(self, value: str):
        self._status = value

    @property
    def items(self) -> List[Dict[str, Any]]:
        return self._items.copy()

    def add_item(self, product: str, price: float, quantity: int = 1):
        """Добавляет товар в заказ"""
        self._items.append({
            'product': product,
            'price': price,
            'quantity': quantity
        })

    def remove_item(self, product: str):
        """Удаляет товар из заказа"""
        self._items = [item for item in self._items if item['product'] != product]

    @abstractmethod
    def calculate_total(self) -> float:
        """Абстрактный метод для расчета общей стоимости"""
        pass

    def __str__(self):
        return f"Заказ №{self._order_id}, Статус: {self._status}"

    def __eq__(self, other):
        if not isinstance(other, Order):
            return False
        return self.calculate_total() == other.calculate_total()

    def __lt__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.calculate_total() < other.calculate_total()

    def __gt__(self, other):
        if not isinstance(other, Order):
            return NotImplemented
        return self.calculate_total() > other.calculate_total()

    def to_dict(self):
        """Преобразует объект в словарь для сериализации"""
        return {
            'order_id': self._order_id,
            'customer': self._customer.to_dict(),
            'order_date': self._order_date.isoformat(),
            'status': self._status,
            'items': self._items,
            'type': self.__class__.__name__
        }

    @classmethod
    def from_dict(cls, data):
        """Создает объект из словаря"""
        from .customers import Customer
        from ..patterns.factory import OrderFactory
        from .address import Address

        customer_data = data['customer']
        customer = Customer(
            name=customer_data['name'],
            email=customer_data['email'],
            phone=customer_data['phone']
        )
        if 'address' in customer_data:
            customer.address = Address.from_dict(customer_data['address'])

        order_type = data.get('type', 'OnlineOrder')

        # Используем фабрику для создания заказа
        order_type_lower = order_type.lower().replace('order', '')
        additional_params = {}

        if order_type == 'OnlineOrder':
            additional_params['payment_method'] = 'credit_card'
        elif order_type == 'PhoneOrder':
            additional_params['operator_name'] = 'Оператор'
        elif order_type == 'StoreOrder':
            additional_params['store_location'] = 'Магазин'

        order = OrderFactory.create_order(
            order_type=order_type_lower,
            order_id=data['order_id'],
            customer=customer,
            order_date=datetime.fromisoformat(data['order_date']),
            **additional_params
        )

        order.status = data['status']
        for item in data['items']:
            order.add_item(item['product'], item['price'], item['quantity'])

        return order
