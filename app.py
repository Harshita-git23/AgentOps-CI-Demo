
def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(total, discount_percent):
    return total - (total * discount_percent / 100)
#app.py