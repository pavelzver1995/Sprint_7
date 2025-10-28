class URL:
    """Класс для хранения URL эндпоинтов API."""
    BASE_URL = 'https://qa-scooter.praktikum-services.ru'

    CREATE_COURIER_URL = f'{BASE_URL}/api/v1/courier'
    DELETE_COURIER_URL = f'{BASE_URL}/api/v1/courier'
    LOGIN_COURIER_URL = f'{BASE_URL}/api/v1/courier/login'

    CREATE_ORDER_URL = f'{BASE_URL}/api/v1/orders'
    GET_ORDERS_URL = f'{BASE_URL}/api/v1/orders'


class Message:
    """Класс для хранения сообщений об ошибках."""
    # Ошибки при создании курьера
    CREATE_COURIER_MISSING_FIELDS = "Недостаточно данных для создания учетной записи"
    CREATE_COURIER_ALREADY_EXISTS = "Этот логин уже используется"

    # Ошибки при логине
    LOGIN_COURIER_NOT_FOUND = "Учетная запись не найдена"
    LOGIN_COURIER_MISSING_FIELDS = "Недостаточно данных для входа"


class TestData:
    """Класс для хранения тестовых данных."""
    NONEXISTENT_LOGIN = 'unknown_login_123_avadakedavra'
    NONEXISTENT_PASSWORD = 'unknown_password_123_avadakedavra'