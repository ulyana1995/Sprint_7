from api.orders_api import OrdersApi
from constants.http_codes import HTTP_CREATED
from constants.response_fields import RESPONSE_FIELD_TRACK
from data.orders_data import create_order_payload
import pytest
import allure

class TestCreateOrder:
    @allure.title("Успешное создание заказа с цветами: {colors}")  
    @pytest.mark.parametrize('colors', [
        ["BLACK"], 
        ["GREY"],
        ["BLACK", "GREY"],
        []  
    ])
    def test_order_creation_success(self, colors):
        payload = create_order_payload(colors)

        response = OrdersApi.create_new_order(payload)    
        response_data = response.json()

        assert response.status_code == HTTP_CREATED
        assert RESPONSE_FIELD_TRACK in response_data

        track = response_data[RESPONSE_FIELD_TRACK]
        assert isinstance(track, int)
