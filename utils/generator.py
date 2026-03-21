import random
import string
import allure


@allure.step("Сгенерировать случайную строку длиной {length}")
def generate_random_string(length=10):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for _ in range(length))


@allure.step("Сгенерировать данные нового курьера")
def generate_courier_data():
    return {
        "login": generate_random_string(10),
        "password": generate_random_string(10),
        "firstName": generate_random_string(10)
    }