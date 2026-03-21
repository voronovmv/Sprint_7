import requests
import pytest
import allure

from data.data import BASE_URL, CREATE_ORDER
from data.order_data import ORDER_BODY


class TestCreateOrder:

    @allure.title("Создание заказа с разными вариантами цвета возвращает track")
    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors_returns_track(self, color):
        payload = ORDER_BODY.copy()
        payload["color"] = color

        response = requests.post(BASE_URL + CREATE_ORDER, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()