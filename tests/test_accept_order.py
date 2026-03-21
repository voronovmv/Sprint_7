import requests
import allure

from data.data import BASE_URL, CREATE_ORDER, GET_ORDER_BY_TRACK, ACCEPT_ORDER
from data.order_data import ORDER_BODY


class TestAcceptOrder:

    @allure.title("Принятие заказа валидным курьером возвращает ok true")
    def test_accept_order_success_returns_ok_true(self, courier):
        order_payload = ORDER_BODY.copy()
        order_payload["color"] = ["BLACK"]

        create_order_response = requests.post(BASE_URL + CREATE_ORDER, json=order_payload)
        track = create_order_response.json()["track"]

        get_order_response = requests.get(
            BASE_URL + GET_ORDER_BY_TRACK,
            params={"t": track}
        )
        order_id = get_order_response.json()["order"]["id"]

        response = requests.put(
            BASE_URL + ACCEPT_ORDER + str(order_id),
            params={"courierId": courier["id"]}
        )

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Принятие заказа без courierId возвращает ошибку")
    def test_accept_order_without_courier_id_returns_error(self):
        response = requests.put(BASE_URL + ACCEPT_ORDER + "1")

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для поиска"

    @allure.title("Принятие заказа с несуществующим courierId возвращает ошибку")
    def test_accept_order_with_nonexistent_courier_id_returns_error(self):
        response = requests.put(
            BASE_URL + ACCEPT_ORDER + "1",
            params={"courierId": 999999999}
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id не существует"

    @allure.title("Принятие заказа без id заказа возвращает ошибку")
    def test_accept_order_without_order_id_returns_error(self, courier):
        response = requests.put(
            BASE_URL + ACCEPT_ORDER,
            params={"courierId": courier["id"]}
        )

        assert response.status_code == 404

    @allure.title("Принятие заказа с несуществующим id заказа возвращает ошибку")
    def test_accept_order_with_nonexistent_order_id_returns_error(self, courier):
        response = requests.put(
            BASE_URL + ACCEPT_ORDER + "999999999",
            params={"courierId": courier["id"]}
        )

        assert response.status_code == 404
        assert response.json()["message"] == "Заказа с таким id не существует"