from utils.helpers import generate_random_string
import allure

def generate_courier_data():
    with allure.step("Генерация значений для создания курьера"):    
        login = generate_random_string(10)
        password = generate_random_string(10)
        first_name = generate_random_string(10)
        return login, password, first_name

def create_courier_payload(login, password, first_name):
    with allure.step("Формирование payload для создания курьера"):       
        return {
            "login": login,
            "password": password,
            "firstName": first_name
        }

def create_login_courier_payload(login, password):
    with allure.step("Формирование payload для логина курьера"):     
        return {
            "login": login,
            "password": password
        }
