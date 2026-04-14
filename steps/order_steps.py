from api.orders_api import OrdersApi
from constants.response_fields import RESPONSE_FIELD_ORDER, RESPONSE_FIELD_ID, RESPONSE_FIELD_TRACK
from data.orders_data import create_order_payload
from data.stations_data import STATION_1
from data.test_data import DEFAULT_COLORS
import allure

def create_order_and_get_response(metro_station=STATION_1, colors=DEFAULT_COLORS):
    if colors is None:
        colors = []

    payload = create_order_payload(colors, metro_station)
    return OrdersApi.create_new_order(payload)

def get_order_id_by_track(track):
    response = OrdersApi.get_order_by_track(track)
    with allure.step("Получение id заказа из респонса"):
        response_data = response.json()
        order_id = response_data[RESPONSE_FIELD_ORDER][RESPONSE_FIELD_ID]
    return order_id
 
def create_order(metro_station=STATION_1, colors=DEFAULT_COLORS):
    order_response = create_order_and_get_response(metro_station, colors)
    with allure.step("Получение track заказа из респонса"):    
        order_track = order_response.json()[RESPONSE_FIELD_TRACK]
    order_id = get_order_id_by_track(order_track)
    return order_id

def create_accepted_order(courier_id, metro_station=STATION_1, colors=DEFAULT_COLORS):
    order_id = create_order(metro_station, colors)
    OrdersApi.accept_order(order_id, courier_id)
    return order_id

def create_completed_order(courier_id, metro_station=STATION_1, colors=DEFAULT_COLORS):
    order_id = create_order(metro_station, colors)
    OrdersApi.accept_order(order_id, courier_id)
    OrdersApi.complete_order(order_id)
    return order_id
