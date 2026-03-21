import requests
import allure

from data.data import BASE_URL, DELETE_COURIER
from helpers.courier import delete_courier


class TestDeleteCourier:

    @allure.title("Удаление существующего курьера возвращает ok true")
    def test_delete_courier_success_returns_ok_true(self, courier):
        response = delete_courier(courier["id"])

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    @allure.title("Удаление курьера без id возвращает ошибку")
    def test_delete_courier_without_id_returns_error(self):
        response = requests.delete(BASE_URL + DELETE_COURIER, timeout=5)

        assert response.status_code == 404

    @allure.title("Удаление несуществующего курьера возвращает ошибку")
    def test_delete_courier_with_nonexistent_id_returns_error(self):
        response = delete_courier(999999999)

        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id нет."