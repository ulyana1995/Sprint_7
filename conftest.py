from api.courier_api import CourierApi
from steps.courier_steps import return_courier_id, create_courier_and_get_credentials
import pytest


@pytest.fixture
def created_courier():
    login, password, _ = create_courier_and_get_credentials() 
    courier_id = return_courier_id(login, password)
    
    yield courier_id

    CourierApi.delete_courier(courier_id)
