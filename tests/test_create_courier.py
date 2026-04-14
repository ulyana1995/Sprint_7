from api.courier_api import CourierApi
from constants.http_codes import HTTP_CREATED, HTTP_CONFLICT, HTTP_BAD_REQUEST
from constants.messages import ERROR_COURIER_ALREADY_EXISTS, ERROR_ACCOUNT_CREATION_MISSING_FIELDS
from constants.response_fields import RESPONSE_FIELD_OK, RESPONSE_FIELD_MESSAGE
from steps.courier_steps import create_courier_and_get_credentials, delete_courier_via_login
from data.courier_data import generate_courier_data, create_courier_payload
from utils.helpers import create_filtered_payload
import pytest
import allure

class TestCreateCourier:
    @allure.title("Успешное создание курьера с разными наборами полей: {fields}")
    @pytest.mark.parametrize('fields', [
        ("login", "password", "firstName"), 
        ("login", "password"),
    ])
    def test_create_courier_success(self, fields):
        login, password, first_name = generate_courier_data()

        courier_data = create_courier_payload(login, password, first_name)
        payload = create_filtered_payload(fields, courier_data)

        response = CourierApi.create_courier(payload)
        response_data = response.json()

        assert response.status_code == HTTP_CREATED
        assert response_data[RESPONSE_FIELD_OK] is True

        delete_courier_via_login(login, password)

    @allure.title("Нельзя создать двух курьеров с одинаковым набором данных")
    def test_create_courier_duplicate_login_fails(self):
        login, password, first_name = create_courier_and_get_credentials()

        payload = create_courier_payload(login, password, first_name)
        response = CourierApi.create_courier(payload)
        response_data = response.json()

        assert response.status_code == HTTP_CONFLICT
        assert ERROR_COURIER_ALREADY_EXISTS in response_data[RESPONSE_FIELD_MESSAGE]

        delete_courier_via_login(login, password)

    @allure.title("Ошибка при создании курьера без обязательных полей: {missing_field}")
    @pytest.mark.parametrize('missing_field', [
        "login",
        "password"
    ])
    def test_create_courier_missing_required_fields(self, missing_field):
        login, password, first_name = generate_courier_data()

        payload = create_courier_payload(login, password, first_name)
        payload.pop(missing_field)

        response = CourierApi.create_courier(payload)
        response_data = response.json()

        assert response.status_code == HTTP_BAD_REQUEST
        assert ERROR_ACCOUNT_CREATION_MISSING_FIELDS in response_data[RESPONSE_FIELD_MESSAGE]
