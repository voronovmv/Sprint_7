import requests
import allure

from data.data import BASE_URL, CREATE_ORDER, GET_ORDER_BY_TRACK
from data.order_data import ORDER_BODY


class TestGetOrderByTrack:

    @allure.title("Получение заказа по треку возвращает объект заказа")
    def test_get_order_by_track_returns_order(self):
        order_payload = ORDER_BODY.copy()
        order_payload["color"] = ["BLACK"]

        create_response = requests.post(BASE_URL + CREATE_ORDER, json=order_payload)
        track = create_response.json()["track"]

        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK, params={"t": track})

        assert response.status_code == 200
        assert "order" in response.json()

    @allure.title("Получение заказа без трека возвращает ошибку")
    def test_get_order_without_track_returns_error(self):
        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Получение заказа по несуществующему треку возвращает ошибку")
    def test_get_order_with_nonexistent_track_returns_error(self):
        response = requests.get(BASE_URL + GET_ORDER_BY_TRACK, params={"t": 999999999})

        assert response.status_code == 404
        assert response.json()["message"] == "Заказ не найден"