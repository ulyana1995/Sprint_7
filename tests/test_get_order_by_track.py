from api.orders_api import OrdersApi
from constants.http_codes import HTTP_STATUS_OK, HTTP_BAD_REQUEST, HTTP_NOT_FOUND
from constants.response_fields import RESPONSE_FIELD_ORDER, RESPONSE_FIELD_ID, RESPONSE_FIELD_MESSAGE, RESPONSE_FIELD_TRACK
from constants.messages import ERROR_SEARCH_MISSING_DATA, ERROR_ORDER_NOT_FOUND
from steps.order_steps import create_order_and_get_response
from data.fake_data import FAKE_ORDER_ID
import allure

class TestGetOrderByTrack:
    @allure.title("Получение объекта заказа по track")
    def test_get_order_by_track_returns_order(self):
        response = create_order_and_get_response()
        order_track = response.json()[RESPONSE_FIELD_TRACK]

        response = OrdersApi.get_order_by_track(order_track)
        response_data = response.json()

        assert response.status_code == HTTP_STATUS_OK
        assert RESPONSE_FIELD_ORDER in response_data

        order = response_data[RESPONSE_FIELD_ORDER]        

        assert isinstance(order, dict)
        assert RESPONSE_FIELD_ID in order

    @allure.title("Ошибка при запросе заказа без track")
    def test_get_order_by_track_without_track(self):
        response = OrdersApi.get_order_by_track()
        response_data = response.json()

        assert response.status_code == HTTP_BAD_REQUEST
        assert ERROR_SEARCH_MISSING_DATA in response_data[RESPONSE_FIELD_MESSAGE]

    @allure.title("Ошибка при запросе несуществующего заказа")
    def test_get_order_by_track_not_found(self): 

        response = OrdersApi.get_order_by_track(FAKE_ORDER_ID) 
        response_data = response.json()

        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_ORDER_NOT_FOUND in response_data[RESPONSE_FIELD_MESSAGE]
        