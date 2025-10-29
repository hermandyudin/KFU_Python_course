from lab4 import *
from lab4.models import OrderNotFoundError
from lab4.patterns.chain_of_responsibility import *
from lab4.patterns.template_method import *
from lab4.meta import OrderMeta
from lab4.utils import check_permissions


def demo_metaclass_functionality():
    """Демонстрация функциональности метакласса"""
    print("=== ДЕМОНСТРАЦИЯ МЕТАКЛАССА ===")

    # Показываем зарегистрированные классы через метакласс
    registry = OrderMeta.get_registered_classes()
    print("Зарегистрированные классы заказов через метакласс:")
    for class_name, class_obj in registry.items():
        print(f"  - {class_name}: {class_obj}")

    print("\nДоступные типы заказов через фабрику:")
    types = OrderFactory.get_available_order_types()
    for order_type in types:
        print(f"  - {order_type}")

    # Демонстрация динамического создания через метакласс
    print("\nДинамическое создание через метакласс:")
    online_class = OrderMeta.get_order_class('OnlineOrder')
    if online_class:
        print(f"Можно создать OnlineOrder через метакласс: {online_class}")


def main():
    # Настройка логирования
    setup_logging()

    # Демонстрация метакласса
    demo_metaclass_functionality()

    # Создание клиента и адреса
    address = Address("ул. Кремлевская, д. 35", "Казань", "125412", "Россия")
    customer = Customer("Герман Дюдин", "german@mail.ru", "+7-800-555-35-35", address)

    print("\n=== ДЕМОНСТРАЦИЯ СИСТЕМЫ УЧЕТА ЗАКАЗОВ ===")

    # Создание заказов через фабрику (которая использует метакласс)
    print("\n1. СОЗДАНИЕ ЗАКАЗОВ ЧЕРЕЗ ФАБРИКУ (С ИСПОЛЬЗОВАНИЕМ МЕТАКЛАССА):")
    online_order = OrderFactory.create_order(
        order_type="online",
        order_id="ONL001",
        customer=customer,
        payment_method="credit_card"
    )

    phone_order = OrderFactory.create_order(
        order_type="phone",
        order_id="PHN001",
        customer=customer,
        operator_name="Олег"
    )

    store_order = OrderFactory.create_order(
        order_type="store",
        order_id="STR001",
        customer=customer,
        store_location="ТЦ 'Кольцо'"
    )

    # Добавление товаров в заказы
    online_order.add_item("Ноутбук", 50000, 1)
    online_order.add_item("Мышь", 2000, 2)

    phone_order.add_item("Смартфон", 30000, 1)
    phone_order.add_item("Чехол", 1500, 1)

    store_order.add_item("Наушники", 8000, 1)
    store_order.add_item("Кабель", 500, 3)

    # Демонстрация функциональности
    print("\n2. ИНФОРМАЦИЯ О ЗАКАЗАХ:")
    print(online_order)
    print(phone_order)
    print(store_order)

    # Расчет стоимости
    print("\n3. РАСЧЕТ СТОИМОСТИ:")
    print(f"Онлайн-заказ: {online_order.calculate_total():.2f} руб.")
    print(f"Телефонный заказ: {phone_order.calculate_total():.2f} руб.")
    print(f"Заказ в магазине: {store_order.calculate_total():.2f} руб.")

    # Отслеживание статуса (интерфейсы)
    print("\n4. ОТСЛЕЖИВАНИЕ СТАТУСА (ИНТЕРФЕЙСЫ):")
    print(online_order.track_status())
    print(phone_order.track_status())
    print(store_order.track_status())

    # Генерация счетов (интерфейсы)
    print("\n5. СЧЕТА (ИНТЕРФЕЙСЫ):")
    print(online_order.generate_invoice())
    print(phone_order.generate_invoice())
    print(store_order.generate_invoice())

    # Логирование и уведомления (миксины)
    print("\n6. ЛОГИРОВАНИЕ И УВЕДОМЛЕНИЯ (МИКСИНЫ):")
    online_order.log_action("Заказ создан", online_order.order_id)
    online_order.send_notification(online_order.order_id, "Заказ готов к отправке!")

    # Сравнение заказов
    print("\n7. СРАВНЕНИЕ ЗАКАЗОВ:")
    orders = [online_order, phone_order, store_order]
    sorted_orders = sorted(orders)
    print("Заказы отсортированы по стоимости:")
    for order in sorted_orders:
        print(f"  {order.order_id}: {order.calculate_total():.2f} руб.")

    # Цепочка ответственности для отмены заказа
    print("\n8. ЦЕПОЧКА ОТВЕТСТВЕННОСТИ:")
    handler = CallCenterOperator(Manager(Admin()))

    # Попытка отмены оператором
    try:
        result = handler.handle_cancellation(online_order, "operator")
        print(f"Оператор: {result}")
    except PermissionDeniedError as e:
        print(f"Оператор не может отменить: {e}")

    # Шаблонный метод
    print("\n9. ШАБЛОННЫЙ МЕТОД:")
    calculators = {
        'online': OnlineOrderCalculator(),
        'phone': PhoneOrderCalculator(),
        'store': StoreOrderCalculator()
    }

    for order_type, calculator in calculators.items():
        if order_type == 'online':
            items = online_order.items
        elif order_type == 'phone':
            items = phone_order.items
        else:
            items = store_order.items

        total = calculator.calculate_total(items)
        print(f"Калькулятор {order_type}: {total:.2f} руб.")

    # Декоратор проверки прав
    print("\n10. ПРОВЕРКА ПРАВ ДОСТУПА (ДЕКОРАТОР):")

    @check_permissions("admin")
    def cancel_order_admin(order, user_role="admin"):
        order.status = "Отменен"
        return f"Заказ {order.order_id} отменен администратором"

    try:
        result = cancel_order_admin(phone_order, user_role="admin")
        print(result)
    except PermissionDeniedError as e:
        print(f"Ошибка прав: {e}")

    # Сериализация
    print("\n11. СЕРИАЛИЗАЦИЯ:")
    orders = [online_order, phone_order, store_order]
    save_orders_to_file(orders, "orders.json")
    print("Заказы сохранены в файл 'orders.json'")

    # Загрузка из файла
    try:
        loaded_orders = load_orders_from_file("orders.json")
        print(f"Загружено заказов: {len(loaded_orders)}")
        for order in loaded_orders:
            print(f"  - {order}")
    except OrderNotFoundError as e:
        print(f"Ошибка загрузки: {e}")

    print("\n=== ДЕМОНСТРАЦИЯ ЗАВЕРШЕНА ===")


if __name__ == "__main__":
    main()
