from api.courier_api import CourierApi
from constants.http_codes import HTTP_STATUS_OK, HTTP_NOT_FOUND
from constants.response_fields import RESPONSE_FIELD_OK, RESPONSE_FIELD_MESSAGE
from constants.messages import ERROR_NOT_FOUND, ERROR_COURIER_NOT_FOUND
from steps.courier_steps import return_courier_id, create_courier_and_get_credentials
from data.fake_data import FAKE_COURIER_ID
import allure

class TestDeleteCourier():
    @allure.title("Успешное удаление курьера")
    def test_delete_courier_success(self):
        login, password, _ = create_courier_and_get_credentials() 
        courier_id = return_courier_id(login, password)

        response = CourierApi.delete_courier(courier_id)
        response_data = response.json()

        assert response.status_code == HTTP_STATUS_OK
        assert response_data[RESPONSE_FIELD_OK] is True

    @allure.title("Ошибка при удалении курьера без id")
    def test_delete_courier_without_id_returns_error(self):
        """Использовано 404 вместо 400"""

        response = CourierApi.delete_courier()

        response_data = response.json()   
        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]  

    @allure.title("Ошибка при удалении несуществующего курьера")
    def test_delete_non_existing_courier(self):
        response = CourierApi.delete_courier(FAKE_COURIER_ID)
        response_data = response.json()
        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_COURIER_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]
