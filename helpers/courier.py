import random
import string
import requests

from data.data import BASE_URL, CREATE_COURIER, LOGIN_COURIER, DELETE_COURIER


def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }


def create_courier(payload):
    return requests.post(BASE_URL + CREATE_COURIER, data=payload)


def login_courier(payload):
    return requests.post(BASE_URL + LOGIN_COURIER, data=payload)


def get_courier_id(login, password):
    login_payload = {
        "login": login,
        "password": password
    }
    response = login_courier(login_payload)
    if response.status_code == 200:
        return response.json()["id"]
    return None


def delete_courier(courier_id):
    return requests.delete(f"{BASE_URL}{DELETE_COURIER}{courier_id}")