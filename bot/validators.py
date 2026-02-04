def validate(order_type, price):
    if order_type.upper() == "LIMIT" and price is None:
        raise ValueError("LIMIT order requires --price")
