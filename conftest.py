import pytest

from utils.generator import generate_courier_data
from helpers.courier import create_courier, get_courier_id, delete_courier


@pytest.fixture
def courier_data():
    return generate_courier_data()


@pytest.fixture
def courier():
    payload = generate_courier_data()
    create_courier(payload)
    courier_id = get_courier_id(payload["login"], payload["password"])

    yield {
        "payload": payload,
        "id": courier_id
    }

    delete_courier(courier_id)