from config import ORDERS_ENDPOINT
import requests
import json
import allure

class OrdersApi:
    @staticmethod
    def create_new_order(payload):
        with allure.step("Отправка запроса на создание заказа"):
            return requests.post(ORDERS_ENDPOINT, json=payload) 

    @staticmethod
    def get_orders(courier_id=None, nearest_station=None, page=None, limit=None):
        with allure.step("Формирование параметров запроса на получение списка заказов"):
            params = {}

            if courier_id is not None:
                params["courierId"] = courier_id

            if nearest_station is not None:
                params["nearestStation"] = json.dumps(nearest_station)

            if page is not None:
                params["page"] = page
                                
            if limit is not None:
                params["limit"] = limit

        with allure.step("Отправка запроса на получение списка заказов"):
            return requests.get(ORDERS_ENDPOINT, params=params)

    @staticmethod
    def get_order_by_track(track=None):
        with allure.step("Формирование параметра запроса на получение заказа по его номеру"):        
            params = None
            if track is not None:
                params ={
                    "t": track
                }
        with allure.step("Отправка запроса на получение заказа по его номеру"):                
            return requests.get(f"{ORDERS_ENDPOINT}/track", params=params) 

    @staticmethod
    def accept_order(order_id=None, courier_id=None):
        with allure.step("Подготовка запроса на accept заказа"):
            params = None
            if courier_id is not None:
                params = {"courierId": courier_id}
            
            url = f"{ORDERS_ENDPOINT}/accept"
            if order_id is not None:
                url = url + f"/{order_id}"

        with allure.step("Отправка запроса на accept заказа"):                
            return requests.put(url, params=params)

    @staticmethod       
    def complete_order(order_id):
        with allure.step("Отправка запроса на complete заказа"):  
            return requests.put(f"{ORDERS_ENDPOINT}/finish/{order_id}")
