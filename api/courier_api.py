from config import COURIER_ENDPOINT
import requests
import allure

class CourierApi:
    @staticmethod  
    def create_courier(payload):
        with allure.step("Отправка запроса на создание курьера"):
            return requests.post(COURIER_ENDPOINT, data=payload)
        
    @staticmethod   
    def delete_courier(courier_id=None):
        with allure.step(f"Подготовка запроса на удаление курьера с id: {courier_id}"):
            url = COURIER_ENDPOINT
            if courier_id is not None:
                url = url + f"/{courier_id}"
        with allure.step(f"Отправка запроса на удаление курьера с id: {courier_id}"):
            return requests.delete(url)
        
    @staticmethod
    def login_courier(payload):
        with allure.step("Отправка запроса на логин курьера"):        
            return requests.post(f"{COURIER_ENDPOINT}/login", data=payload) 
    