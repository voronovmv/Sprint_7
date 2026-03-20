import requests
from data.data import BASE_URL, DELETE_COURIER
from helpers.courier import delete_courier


class TestDeleteCourier:

    def test_delete_courier_success_returns_ok_true(self, courier):
        response = delete_courier(courier["id"])

        assert response.status_code == 200
        assert response.json() == {"ok": True}

    def test_delete_courier_without_id_returns_error(self):
        response = requests.delete(BASE_URL + DELETE_COURIER)

        assert response.status_code == 404

    def test_delete_courier_with_nonexistent_id_returns_error(self):
        response = delete_courier(999999999)

        assert response.status_code == 404
        assert response.json()["message"] == "Курьера с таким id нет."