from datetime import datetime
from ..meta import OrderMeta
from ..models.exceptions import InvalidOrderError


class OrderFactory:
    """Фабрика для создания заказов"""

    @staticmethod
    def create_order(order_type: str, order_id: str, customer: 'Customer',
                     order_date: datetime = None, **kwargs) -> 'Order':
        """
        Создает заказ указанного типа

        Args:
            order_type: Тип заказа ('online', 'phone', 'store')
            order_id: ID заказа
            customer: Объект клиента
            order_date: Дата заказа (по умолчанию текущая дата)
            **kwargs: Дополнительные параметры для конкретного типа заказа

        Returns:
            Объект заказа соответствующего типа
        """
        if order_date is None:
            order_date = datetime.now()

        order_type = order_type.lower()

        # Маппинг типов на классы
        type_to_class = {
            'online': 'OnlineOrder',
            'phone': 'PhoneOrder',
            'store': 'StoreOrder'
        }

        class_name = type_to_class.get(order_type)
        if not class_name:
            raise InvalidOrderError(f"Неизвестный тип заказа: {order_type}")

        # Получаем класс из реестра метакласса
        order_class = OrderMeta.get_order_class(class_name)
        if not order_class:
            raise InvalidOrderError(f"Класс заказа {class_name} не зарегистрирован")

        # Создаем экземпляр
        return order_class(order_id, customer, order_date, **kwargs)

    @staticmethod
    def get_available_order_types():
        """Возвращает доступные типы заказов"""
        return list(OrderMeta.get_registered_classes().keys())
