from api.orders_api import OrdersApi
from constants.http_codes import HTTP_STATUS_OK, HTTP_NOT_FOUND
from constants.messages import ERROR_COURIER_NOT_FOUND_WITH_ID
from constants.response_fields import RESPONSE_FIELD_MESSAGE, RESPONSE_FIELD_ORDERS, RESPONSE_FIELD_PAGE_INFO, RESPONSE_FIELD_COURIER_ID, RESPONSE_FIELD_PAGE, RESPONSE_FIELD_LIMIT, RESPONSE_FIELD_METRO_STATION
from steps.order_steps import create_accepted_order, create_completed_order
from data.fake_data import FAKE_COURIER_ID
from data.stations_data import STATION_1, STATION_2, STATION_3, STATIONS_FILTER
from data.pagination_data import LIMIT_PAGE
from utils.order_helpers import extract_order_ids
import allure
import pytest

class TestGetOrdersList:
    @allure.title("Получение списка заказов без параметров")
    def test_get_orders_list_without_params(self):
        response = OrdersApi.get_orders()
        assert response.status_code == HTTP_STATUS_OK

        data = response.json()

        assert RESPONSE_FIELD_ORDERS in data
        assert isinstance(data[RESPONSE_FIELD_ORDERS], list)  

    @allure.title("Получение заказов по courierId")
    def test_get_orders_by_courier_id_returns_orders_list(self, created_courier):
        courier_id = created_courier
        response = OrdersApi.get_orders(courier_id)

        assert response.status_code == HTTP_STATUS_OK

        data = response.json()

        assert RESPONSE_FIELD_ORDERS in data
        assert isinstance(data[RESPONSE_FIELD_ORDERS], list)

    @allure.title("Заказы курьера содержат accepted заказ")    
    def test_get_orders_by_courier_contains_accepted_order(self, created_courier):    
        courier_id = created_courier

        order_id = create_accepted_order(courier_id)
        response = OrdersApi.get_orders(courier_id)

        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id in order_ids

    @allure.title("Заказы курьера содержат completed заказ")    
    def test_get_orders_by_courier_contains_completed_order(self, created_courier):    
        courier_id = created_courier

        order_id = create_completed_order(courier_id)
        response = OrdersApi.get_orders(courier_id)

        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id in order_ids

    @allure.title("Ошибка при получении заказов с невалидным courierId")  
    def test_get_orders_by_courier_invalid_id_returns_error(self):    
        response = OrdersApi.get_orders(FAKE_COURIER_ID)
        response_data = response.json()
        
        assert response.status_code == HTTP_NOT_FOUND
        assert ERROR_COURIER_NOT_FOUND_WITH_ID.format(FAKE_COURIER_ID) in response_data[RESPONSE_FIELD_MESSAGE]

    @allure.title("Accepted заказы возвращаются при фильтрации по станциям метро")
    def test_get_accepted_orders_filtered_by_nearest_station(self, created_courier):
        courier_id = created_courier   
        order_id_1 = create_accepted_order(courier_id, STATION_1)
        order_id_2 = create_accepted_order(courier_id, STATION_2)           

        response = OrdersApi.get_orders(courier_id, STATIONS_FILTER)
        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id_1 in order_ids
        assert order_id_2 in order_ids

    @allure.title("Accepted заказы вне фильтра станции метро не возвращаются")
    def test_accepted_orders_outside_nearest_station_are_excluded(self, created_courier):
        courier_id = created_courier   
        order_id = create_accepted_order(courier_id, STATION_3)
        
        response = OrdersApi.get_orders(courier_id, STATIONS_FILTER)
        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id not in order_ids

    @allure.title("Completed заказы возвращаются при фильтрации по станциям метро")
    def test_get_completed_orders_filtered_by_nearest_station(self, created_courier):
        courier_id = created_courier   
        order_id_1 = create_completed_order(courier_id, STATION_1)
        order_id_2 = create_completed_order(courier_id, STATION_2)           

        response = OrdersApi.get_orders(courier_id, STATIONS_FILTER)
        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id_1 in order_ids
        assert order_id_2 in order_ids

    @allure.title("Completed заказы вне фильтра станции метро не возвращаются")
    def test_completed_orders_outside_nearest_station_are_excluded(self, created_courier):
        courier_id = created_courier   
        order_id = create_completed_order(courier_id, STATION_3)         

        response = OrdersApi.get_orders(courier_id, STATIONS_FILTER)
        assert response.status_code == HTTP_STATUS_OK

        orders = response.json()[RESPONSE_FIELD_ORDERS]
        order_ids = extract_order_ids(orders)

        assert order_id not in order_ids

    @allure.title("Количество заказов соответствует заданному лимиту")
    @pytest.mark.parametrize("limit", [1, 10, 30])
    def test_get_orders_returns_correct_amount_by_limit(self, limit):
        page = 1
        response = OrdersApi.get_orders(None, None, page, limit)

        data = response.json()
        orders = data[RESPONSE_FIELD_ORDERS]
        page_info = data[RESPONSE_FIELD_PAGE_INFO]

        assert response.status_code == HTTP_STATUS_OK
        assert RESPONSE_FIELD_ORDERS in response.json()

        assert len(orders) <= limit

        for order in orders:
            assert order[RESPONSE_FIELD_COURIER_ID] is None

        assert page_info[RESPONSE_FIELD_PAGE] == page
        assert page_info[RESPONSE_FIELD_LIMIT] == limit 


    @allure.title("Корректное количество заказов при лимите и станциях метро")
    @pytest.mark.parametrize("nearest_stations", [
        ["1", "2"],
        ["1"] 
    ])
    def test_get_orders_with_metro_station_filter_and_limit(self, nearest_stations):
        page = 1
        response = OrdersApi.get_orders(None, nearest_stations, page, LIMIT_PAGE)
        data = response.json()
        orders = data[RESPONSE_FIELD_ORDERS]

        page_info = data[RESPONSE_FIELD_PAGE_INFO]  

        assert response.status_code == HTTP_STATUS_OK
        assert RESPONSE_FIELD_ORDERS in response.json() 

        assert len(orders) <= LIMIT_PAGE

        for order in orders:
            assert order[RESPONSE_FIELD_METRO_STATION] in nearest_stations

        assert page_info[RESPONSE_FIELD_PAGE] == page
        assert page_info[RESPONSE_FIELD_LIMIT] == LIMIT_PAGE 
    