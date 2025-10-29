"""
Пакет для учета и управления заказами в интернет-магазине
"""

from .models.orders import Order, OnlineOrder, PhoneOrder, StoreOrder
from .models.customers import Customer
from .models.address import Address
from .patterns.factory import OrderFactory
from .utils import setup_logging, save_orders_to_file, load_orders_from_file

__all__ = [
    'Order',
    'OnlineOrder',
    'PhoneOrder',
    'StoreOrder',
    'Customer',
    'Address',
    'OrderFactory',
    'setup_logging',
    'save_orders_to_file',
    'load_orders_from_file'
]
