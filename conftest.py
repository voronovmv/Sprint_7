import pytest

from helpers.courier import (
    generate_courier_data,
    create_courier,
    get_courier_id,
    delete_courier
)


@pytest.fixture
def courier_data():
    return generate_courier_data()


@pytest.fixture
def courier():
    payload = generate_courier_data()
    create_response = create_courier(payload)
    courier_id = get_courier_id(payload["login"], payload["password"])

    yield {
        "payload": payload,
        "response": create_response,
        "id": courier_id
    }

    current_id = get_courier_id(payload["login"], payload["password"])
    if current_id is not None:
        delete_courier(current_id)