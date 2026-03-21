import requests
import allure

from data.data import BASE_URL, GET_ORDERS


class TestGetOrders:

    @allure.title("Получение списка заказов возвращает список orders")
    def test_get_orders_returns_list(self):
        response = requests.get(BASE_URL + GET_ORDERS)
        body = response.json()

        assert response.status_code == 200
        assert "orders" in body
        assert isinstance(body["orders"], list)