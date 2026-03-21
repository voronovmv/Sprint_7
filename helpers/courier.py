import requests
import allure

from data.data import BASE_URL, CREATE_COURIER, LOGIN_COURIER, DELETE_COURIER


@allure.step("Создать курьера")
def create_courier(payload):
    return requests.post(BASE_URL + CREATE_COURIER, data=payload)


@allure.step("Авторизовать курьера")
def login_courier(payload):
    return requests.post(BASE_URL + LOGIN_COURIER, data=payload)


@allure.step("Получить id курьера")
def get_courier_id(login, password):
    login_payload = {
        "login": login,
        "password": password
    }
    response = login_courier(login_payload)
    return response.json()["id"]


@allure.step("Удалить курьера с id={courier_id}")
def delete_courier(courier_id):
    return requests.delete(f"{BASE_URL}{DELETE_COURIER}{courier_id}")