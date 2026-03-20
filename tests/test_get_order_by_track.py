import requests
from data.data import BASE_URL, CREATE_ORDER, GET_ORDER_BY_TRACK


class TestGetOrderByTrack:

    def test_get_order_by_track_returns_order(self):
        order_payload = {
            "firstName": "Макс",
            "lastName": "Тест",
            "address": "Москва",
            "metroStation": 1,
            "phone": "+79999999999",
            "rentTime": 3,
            "deliveryDate": "2026-03-20",
            "comment": "тест",
            "color": ["BLACK"]
        }

        create_response = requests.post(BASE_URL + CREATE_ORDER, json=order_payload)
        track = create_response.json()["track"]

        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK, params={"t": track})

        assert response.status_code == 200
        assert "order" in response.json()

    def test_get_order_without_track_returns_error(self):
        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    def test_get_order_with_nonexistent_track_returns_error(self):
        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK, params={"t": 999999999})

        assert response.status_code == 404
        assert response.json()["message"] == "Заказ не найден"