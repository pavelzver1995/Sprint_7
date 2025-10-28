import requests
import allure
from data import URL


class CourierMethods:
    """Методы для работы с API курьера."""
    
    @staticmethod
    @allure.step('Создание курьера')
    def create_courier(body):
        return requests.post(URL.CREATE_COURIER_URL, json=body)

    @staticmethod
    @allure.step('Авторизация курьера')
    def login_courier(login, password):
        return requests.post(URL.LOGIN_COURIER_URL, json={"login": login, "password": password})

    @staticmethod
    @allure.step('Удаление курьера')
    def delete_courier(courier_id):
        return requests.delete(f"{URL.DELETE_COURIER_URL}/{courier_id}")