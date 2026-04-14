from utils.helpers import generate_random_first_name, generate_random_last_name, generate_random_address, generate_random_phone, generate_random_comment
from data.stations_data import STATION_1 
from data.test_data import DEFAULT_COLORS
from datetime import datetime, timedelta
import allure

def create_order_payload(color=DEFAULT_COLORS, metro_station=STATION_1):
    with allure.step("Генерация payload для создания заказа"):    
        return {
            "firstName": generate_random_first_name(),
            "lastName": generate_random_last_name(),
            "address": generate_random_address(),
            "metroStation": metro_station,
            "phone": generate_random_phone(),
            "rentTime": 2,
            "deliveryDate": (datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d'),
            "comment": generate_random_comment(),
            "color": color
        }
