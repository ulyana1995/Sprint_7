import allure

@allure.step("Формирование списка из id ордеров, полученных из респонса")
def extract_order_ids(orders):
    order_ids = []
    for order in orders:
        current_id = order["id"]
        order_ids.append(current_id)
    return order_ids
