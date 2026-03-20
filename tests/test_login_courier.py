from helpers.courier import login_courier


class TestLoginCourier:

    def test_login_success_returns_id(self, courier):
        payload = {
            "login": courier["payload"]["login"],
            "password": courier["payload"]["password"]
        }

        response = login_courier(payload)

        assert response.status_code == 200
        assert "id" in response.json()

    def test_login_with_wrong_password_returns_error(self, courier):
        payload = {
            "login": courier["payload"]["login"],
            "password": "wrong_password"
        }

        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"

    def test_login_without_login_returns_error(self):
        payload = {
            "password": "12345"
        }

        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    def test_login_without_password_returns_error(self):
        payload = {
            "login": "some_login",
            "password": ""
        }

        response = login_courier(payload)

        assert response.status_code == 400
        assert response.json()["message"] == "Недостаточно данных для входа"

    def test_login_nonexistent_user_returns_error(self):
        payload = {
            "login": "nonexistent_user_123",
            "password": "12345"
        }

        response = login_courier(payload)

        assert response.status_code == 404
        assert response.json()["message"] == "Учетная запись не найдена"