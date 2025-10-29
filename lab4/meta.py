from abc import ABCMeta


class OrderMeta(ABCMeta):
    """Метакласс для автоматической регистрации подклассов Order"""

    _registry = {}

    def __init__(cls, name, bases, attrs):
        super().__init__(name, bases, attrs)
        if name != 'Order':  # Не регистрируем сам абстрактный класс
            OrderMeta._registry[name] = cls

    @classmethod
    def get_order_class(mcs, order_type: str):
        """Возвращает класс заказа по типу"""
        return mcs._registry.get(order_type)

    @classmethod
    def get_registered_classes(mcs):
        """Возвращает все зарегистрированные классы"""
        return mcs._registry.copy()
