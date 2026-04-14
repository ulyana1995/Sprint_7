from faker import Faker
import random
import string

fake = Faker()

def generate_random_string(length):
    letters = string.ascii_lowercase
    random_string = ''.join(random.choice(letters) for i in range(length))
    return random_string

def create_filtered_payload(fields, all_data):
    payload = {}
    for key in fields:
        payload[key] = all_data[key]
    return payload

def generate_random_first_name():
    return fake.first_name()

def generate_random_last_name():
    return fake.last_name()

def generate_random_address():
    return fake.address()

def generate_random_phone():
    return fake.phone_number()

def generate_random_comment():
    return fake.text(max_nb_chars=20)
