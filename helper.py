from generators import generate_order_data


def modify_order_data(key, value):
    """Изменяет значение указанного ключа в данных заказа."""
    body = generate_order_data()
    body[key] = value
    return body