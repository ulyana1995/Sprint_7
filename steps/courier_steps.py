from api.courier_api import CourierApi
from constants.response_fields import RESPONSE_FIELD_ID
from data.courier_data import create_login_courier_payload
from data.courier_data import create_courier_payload, generate_courier_data
import allure

def return_courier_id(login, password):
    payload = create_login_courier_payload(login, password)
    response = CourierApi.login_courier(payload)

    with allure.step("Извлекаем id из респонса"):
            response_data = response.json()
            courier_id = response_data[RESPONSE_FIELD_ID]
    return courier_id

def delete_courier_via_login(login, password):
    courier_id = return_courier_id(login, password)
    CourierApi.delete_courier(courier_id)

def create_courier_and_get_credentials():
    login, password, first_name = generate_courier_data() 

    payload = create_courier_payload(login, password, first_name)
    CourierApi.create_courier(payload)

    return login, password, first_name   
      
