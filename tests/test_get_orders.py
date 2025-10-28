import allure
from methods.order_methods import OrderMethods


@allure.feature('Список заказов')
class TestGetOrders:

    @allure.title('Проверка получения списка всех заказов')
    def test_get_order_list_success(self):
        response = OrderMethods.get_orders()

        assert response.status_code == 200
        
        response_data = response.json()
        assert 'orders' in response_data
        assert isinstance(response_data['orders'], list)