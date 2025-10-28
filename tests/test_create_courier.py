import pytest
import allure
from generators import generate_fake_courier
from methods.courier_methods import CourierMethods
from data import Message


@allure.feature('Создание курьера')
class TestCreateCourier:

    @allure.title('Успешное создание курьера')
    def test_create_courier_success(self, delete_courier):
        courier_data = generate_fake_courier()
        
        response = CourierMethods.create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == {'ok': True}
        
        delete_courier.append((courier_data['login'], courier_data['password']))

    @allure.title('Нельзя создать курьера с занятым логином')
    def test_create_courier_with_existing_login_conflict(self, create_and_delete_courier):
        login, password = create_and_delete_courier

        response = CourierMethods.create_courier({'login': login, 'password': password})

        assert response.status_code == 409
        assert Message.CREATE_COURIER_ALREADY_EXISTS in response.json().get('message')

    @pytest.mark.parametrize('field', ['login', 'password'])
    @allure.title('Нельзя создать курьера без обязательного поля {field}')
    def test_create_courier_without_required_field_error(self, field):
        courier_data = generate_fake_courier()
        del courier_data[field]

        response = CourierMethods.create_courier(courier_data)

        assert response.status_code == 400
        assert response.json().get('message') == Message.CREATE_COURIER_MISSING_FIELDS