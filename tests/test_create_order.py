import requests
import pytest
from data.data import BASE_URL, CREATE_ORDER


class TestCreateOrder:

    @pytest.mark.parametrize("color", [
        ["BLACK"],
        ["GREY"],
        ["BLACK", "GREY"],
        []
    ])
    def test_create_order_with_different_colors_returns_track(self, color):
        payload = {
            "firstName": "Макс",
            "lastName": "Тест",
            "address": "Москва",
            "metroStation": 1,
            "phone": "+79999999999",
            "rentTime": 3,
            "deliveryDate": "2026-03-20",
            "comment": "тест",
            "color": color
        }

        response = requests.post(BASE_URL + CREATE_ORDER, json=payload)

        assert response.status_code == 201
        assert "track" in response.json()