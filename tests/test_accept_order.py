from api.orders_api import OrdersApi
from constants.http_codes import HTTP_STATUS_OK, HTTP_BAD_REQUEST, HTTP_NOT_FOUND
from constants.response_fields import RESPONSE_FIELD_OK, RESPONSE_FIELD_MESSAGE, RESPONSE_FIELD_TRACK
from constants.messages import ERROR_SEARCH_MISSING_DATA, ERROR_COURIER_NOT_FOUND_BY_ID, ERROR_ORDER_NOT_FOUND_BY_ID, ERROR_NOT_FOUND
from steps.order_steps import create_order_and_get_response, get_order_id_by_track
from data.fake_data import FAKE_COURIER_ID, FAKE_ORDER_ID
import allure

class TestAcceptOrder:
    @allure.title("Успешное принятие заказа")
    def test_accept_order_success_response(self, created_courier):
        courier_id = created_courier

        order_response = create_order_and_get_response()
        order_track = order_response.json()[RESPONSE_FIELD_TRACK]
        order_id = get_order_id_by_track(order_track)

        accept_response = OrdersApi.accept_order(order_id, courier_id)
        response_data = accept_response.json()

        assert accept_response.status_code == HTTP_STATUS_OK
        assert response_data[RESPONSE_FIELD_OK] is True

    @allure.title("Ошибка при принятии заказа без id курьера")
    def test_accept_order_without_courier(self):
        order_response = create_order_and_get_response()
        order_track = order_response.json()[RESPONSE_FIELD_TRACK]
        order_id = get_order_id_by_track(order_track)

        accept_response = OrdersApi.accept_order(order_id)
        response_data = accept_response.json()

        assert accept_response.status_code == HTTP_BAD_REQUEST
        assert ERROR_SEARCH_MISSING_DATA in response_data[RESPONSE_FIELD_MESSAGE] 


    @allure.title("Ошибка при принятии заказа с невалидным id курьера")
    def test_accept_order_invalid_courier_id(self):  
        
        order_response = create_order_and_get_response()
        order_track = order_response.json()[RESPONSE_FIELD_TRACK]
        order_id = get_order_id_by_track(order_track)

        accept_response = OrdersApi.accept_order(order_id, FAKE_COURIER_ID)
        response_data = accept_response.json()

        assert accept_response.status_code == HTTP_NOT_FOUND
        assert ERROR_COURIER_NOT_FOUND_BY_ID in response_data[RESPONSE_FIELD_MESSAGE]

    @allure.title("Ошибка при принятии заказа без id заказа")
    def test_accept_order_without_order_id(self, created_courier):
        """Использовано 404 вместо 400"""

        courier_id = created_courier

        response = OrdersApi.accept_order(None, courier_id)   
        response_data = response.json()    
        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]

    @allure.title("Ошибка при принятии несуществующего заказа")
    def test_accept_order_nonexistent_order_id(self, created_courier):
        courier_id = created_courier

        response = OrdersApi.accept_order(FAKE_ORDER_ID, courier_id)   
        response_data = response.json()        

        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_ORDER_NOT_FOUND_BY_ID in response_data[RESPONSE_FIELD_MESSAGE]
            