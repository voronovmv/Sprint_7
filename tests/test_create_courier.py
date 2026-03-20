from helpers.courier import create_courier, get_courier_id, delete_courier


class TestCreateCourier:

    def test_create_courier_success_returns_ok_true(self, courier_data):
        response = create_courier(courier_data)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

        courier_id = get_courier_id(courier_data["login"], courier_data["password"])
        if courier_id is not None:
            delete_courier(courier_id)

    def test_create_duplicate_courier_returns_error(self, courier_data):
        first_response = create_courier(courier_data)
        second_response = create_courier(courier_data)

        assert first_response.status_code == 201
        assert second_response.status_code == 409
        assert second_response.json()["message"] == "Этот логин уже используется. Попробуйте другой."

        courier_id = get_courier_id(courier_data["login"], courier_data["password"])
        if courier_id is not None:
            delete_courier(courier_id)

    def test_create_courier_without_login_returns_error(self, courier_data):
        payload = {
            "password": courier_data["password"],
            "firstName": courier_data["firstName"]
        }

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"

    def test_create_courier_without_password_returns_error(self, courier_data):
        payload = {
            "login": courier_data["login"],
            "firstName": courier_data["firstName"]
        }

        response = create_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для создания учетной записи"