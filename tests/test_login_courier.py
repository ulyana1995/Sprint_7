
from api.courier_api import CourierApi
from constants.http_codes import HTTP_STATUS_OK, HTTP_BAD_REQUEST, HTTP_NOT_FOUND 
from constants.messages import ERROR_MISSING_DATA, ERROR_ACCOUNT_NOT_FOUND
from constants.response_fields import RESPONSE_FIELD_ID, RESPONSE_FIELD_MESSAGE
from steps.courier_steps import create_courier_and_get_credentials, delete_courier_via_login
from data.courier_data import create_login_courier_payload, generate_courier_data
import pytest
import allure

class TestLoginCourier:
    @allure.title("Успешная авторизация курьера")    
    def test_login_courier_success(self):
        login, password, _ = create_courier_and_get_credentials()

        payload = create_login_courier_payload(login, password)

        response = CourierApi.login_courier(payload)
        response_data = response.json()

        assert response.status_code == HTTP_STATUS_OK
        assert response_data[RESPONSE_FIELD_ID] > 0

        delete_courier_via_login(login, password)


    @allure.title("Ошибка при авторизации без обязательных полей {missing_field}") 
    @pytest.mark.parametrize('missing_field', [
        "login", 
        "password"
    ])
    def test_login_courier_without_required_field_returns_error(self, missing_field):
        """Если вызов без пароля, то возвращается 500 ошибка"""

        login, password, _ = create_courier_and_get_credentials()

        payload = create_login_courier_payload(login, password)
        payload.pop(missing_field)

        response = CourierApi.login_courier(payload)
        response_data = response.json()

        assert response.status_code == HTTP_BAD_REQUEST
        assert ERROR_MISSING_DATA in response_data[RESPONSE_FIELD_MESSAGE]

        delete_courier_via_login(login, password)        

    @allure.title("Ошибка при авторизации с некорректными данными в полях {incorrect_fields}") 
    @pytest.mark.parametrize('incorrect_fields', [
        ("login",), 
        ("password",),
        ("login", "password"),    
    ])
    def test_login_courier_with_invalid_credentials_returns_error(self, incorrect_fields):
        login, password, _ = create_courier_and_get_credentials()
        payload = create_login_courier_payload(login, password)

        for field in incorrect_fields:
            payload[field] = payload[field] + "1"
        
        response = CourierApi.login_courier(payload)    
        response_data = response.json()

        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_ACCOUNT_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]

        delete_courier_via_login(login, password) 

    @allure.title("Ошибка при авторизации несуществующего курьера") 
    def test_login_with_nonexistent_courier_returns_error(self):
        login, password, _ = generate_courier_data()

        payload = create_login_courier_payload(login, password)
        response = CourierApi.login_courier(payload) 
        response_data = response.json()

        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_ACCOUNT_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]
