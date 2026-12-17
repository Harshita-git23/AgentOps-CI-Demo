
def calculate_total(price, quantity):
    return price * quantity


def calculate_discount(total, discount_percent):
    # Intentional bug: incorrect discount calculation.
    return total - discount_percent
#app.py