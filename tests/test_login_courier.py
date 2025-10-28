import pytest
import allure
from generators import generate_fake_courier
from methods.courier_methods import CourierMethods
from data import Message, TestData


@allure.feature('Логин курьера')
class TestLoginCourier:

    @allure.title('Успешная авторизация курьера')
    def test_login_courier_success(self, create_and_delete_courier):
        login, password = create_and_delete_courier

        response = CourierMethods.login_courier(login, password)

        assert response.status_code == 200
        response_data = response.json()
        assert 'id' in response_data
        assert isinstance(response_data['id'], int)

    @allure.title('Нельзя авторизоваться без логина')
    def test_login_courier_without_login_error(self, delete_courier):
        courier_data = generate_fake_courier()
        
        create_response = CourierMethods.create_courier(courier_data)
        assert create_response.status_code == 201
        delete_courier.append((courier_data['login'], courier_data['password']))

        response = CourierMethods.login_courier('', courier_data['password'])

        assert response.status_code == 400
        assert response.json().get('message') == Message.LOGIN_COURIER_MISSING_FIELDS

    @allure.title('Нельзя авторизоваться без пароля')
    def test_login_courier_without_password_error(self, delete_courier):
        courier_data = generate_fake_courier()
        
        create_response = CourierMethods.create_courier(courier_data)
        assert create_response.status_code == 201
        delete_courier.append((courier_data['login'], courier_data['password']))

        response = CourierMethods.login_courier(courier_data['login'], '')

        assert response.status_code == 400
        assert response.json().get('message') == Message.LOGIN_COURIER_MISSING_FIELDS

    @allure.title('Нельзя авторизоваться с несуществующим логином')
    def test_login_courier_invalid_login_error(self, create_and_delete_courier):
        _, password = create_and_delete_courier

        response = CourierMethods.login_courier(TestData.NONEXISTENT_LOGIN, password)

        assert response.status_code == 404
        assert response.json().get('message') == Message.LOGIN_COURIER_NOT_FOUND

    @allure.title('Нельзя авторизоваться с несуществующим паролем')
    def test_login_courier_invalid_password_error(self, create_and_delete_courier):
        login, _ = create_and_delete_courier

        response = CourierMethods.login_courier(login, TestData.NONEXISTENT_PASSWORD)

        assert response.status_code == 404
        assert response.json().get('message') == Message.LOGIN_COURIER_NOT_FOUND